#!/usr/bin/env python3
"""GPOS CDU/Froggy v0.2: split the hash-pinned one-step recipe for the EXISTING v0.1 pipe.

Local/source-only. No network/deployment/installation and no change to previous cloud function.
Only works with the exact approved SDK35 FIX01 .sh source bytes.
"""
from __future__ import annotations
import argparse, base64, hashlib, json, pathlib, re, zipfile, io, sys

ONE_SH_SHA = "9e363cfd08cc6f4520262c31ae4d5ca2877c1b8f408fa30637578e8cfc9f0d51"
ZIP_SHA = "0101e348024524bc003b225fc035c4072589a629e1cba37d42dc261d73f6ea56"
OLD_V01_SHA = "7ec5c0bf238bb4fffdf89eb3bba9cf07b1ad94d4384c98e30333150cd2b92a04"
PREFIX = "gpos-s8-cdu-test-bake-v1"
BASE = f"https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/{PREFIX}"
START = b"\n__GPOS_FROGGY_ZIP_BEGIN__\n"
END = b"\n__GPOS_FROGGY_ZIP_END__\n"

def sha(x: bytes) -> str:
    return hashlib.sha256(x).hexdigest()

def exactly(s: str, old: str, new: str) -> str:
    n = s.count(old)
    if n != 1: raise ValueError(f"expected exactly one anchor ({n} found): {old[:70]!r}")
    return s.replace(old, new, 1)

def between(s: str, start: str, end: str, replacement: str) -> str:
    a=s.find(start);b=s.find(end)
    if a<0 or b<0 or b<=a or s.count(start)!=1 or s.count(end)!=1:
        raise ValueError(f"source anchor missing or repeated: {start[:40]}")
    return s[:a]+replacement+s[b:]

def split_one_step(raw: bytes, strict: bool=True):
    if strict and (len(raw)!=153279 or sha(raw)!=ONE_SH_SHA):
        raise ValueError("SOURCE_SHA_OR_SIZE_MISMATCH - no adaptation")
    if raw.count(START)!=1 or raw.count(END)!=1 or not raw.endswith(END):
        raise ValueError("source archive boundary is not unique")
    before, tail = raw.split(START,1)
    encoded = tail[:-len(END)]
    zip_bytes = base64.b64decode(encoded.replace(b"\n", b""),validate=True)
    if strict and (len(zip_bytes)!=94634 or sha(zip_bytes)!=ZIP_SHA):
        raise ValueError("embedded v0.2 source ZIP pin mismatch")
    # The SHA pin is the primary gate. Independently admit every source member
    # against the signed-off internal receipt, even during the synthetic tests.
    # This guards against a misleading member-name-only PASS and duplicate ZIP paths.
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as z:
        members=z.infolist()
        if z.testzip() is not None: raise ValueError("embedded v0.2 source ZIP CRC failure")
        if len(members) != len(set(x.filename for x in members)):
            raise ValueError("embedded source ZIP contains duplicate paths")
        prefix="source/CDUMediaPlayerTEST/"
        actual={}
        for info in members:
            name=info.filename
            posix=pathlib.PurePosixPath(name)
            if (not name or name.startswith(('/', '\\')) or '\\' in name
                    or posix.is_absolute() or '..' in posix.parts
                    or (info.external_attr >> 16) & 0o170000 == 0o120000):
                raise ValueError("unsafe source ZIP member")
            if info.is_dir() or not name.startswith(prefix):
                continue
            rel=name[len(prefix):]
            if not rel or info.file_size>2_000_000:
                raise ValueError("unsafe or oversized source member")
            data=z.read(info)
            actual[rel]={"size":len(data),"sha256":sha(data)}
        receipt=json.loads(z.read("FROGGY_V02_SOURCE_RECEIPT.json"))
        if receipt.get("package")!="com.gpos.mediaplayer.cdu" or receipt.get("candidate_version_code")!=2:
            raise ValueError("embedded v0.2 receipt identity mismatch")
        if actual!=receipt.get("file_manifest"):
            raise ValueError("embedded source file sizes or hashes differ from receipt")
        if strict and len(actual)!=78:
            raise ValueError("approved source member count mismatch")
    return before.decode("ascii")+"\n", zip_bytes

def adapt_bake(source: str) -> str:
    s=source
    s=exactly(s,
      '# Exact v0.2 source embedded below as a hash-pinned input; NO separate ZIP download.',
      '# Exact v0.2 source arrives as authenticated, hash-pinned /v02/bundle; no manual Owner file download.')
    s=exactly(s,
      "[ \"$#\" -eq 0 ] || hold 'no arguments expected: source already hash-pinned inside script'",
      "[ \"$#\" -eq 1 ] || hold 'expected authenticated, SHA-verified v0.2 ZIP path'\n"
      "[ -f \"$1\" ] && [ ! -L \"$1\" ] || hold 'authenticated ZIP missing or symlink'\n"
      f"[ \"$(sha256sum \"$1\" | cut -d' ' -f1)\" = '{ZIP_SHA}' ] || hold 'authenticated ZIP fingerprint mismatch'\n"
      "unzip -tqq \"$1\" || hold 'authenticated ZIP CRC invalid'")
    s=between(s,
      "# Decode the exact exported Library ZIP, verify its fingerprint and ALL source member hashes.\n",
      "python3 - \"$SOURCE_ZIP\" \"$WORK/project\" <<'GPOS_FROGGY_EXTRACT'",
      "# Existing authenticated /v02/bundle provides the original exact ZIP; this version NEVER embeds it.\n"
      "# v0.2 file-by-file receipt admission below remains unchanged.\n"
      "SOURCE_ZIP=\"$1\"\n")
    # Strict no-user-download and no external dependency download: only reuse existing local pinned SDK/AAR.
    s=between(s,
      "# T2-A05: qualify a read-only original VLC AAR or obtain exactly 3.7.6 into PRIVATE scratch.\n",
      "[ -f \"$AAR\" ] && [ -s \"$AAR\" ] && [ ! -L \"$AAR\" ] || hold 'pinned libVLC AAR not available'",
      "[ -n \"$AAR\" ] || hold 'approved libVLC 3.7.6 missing locally; downloads forbidden'\n")
    s=between(s,
      "# If the official SDK35 JAR contains platform resources it can be passed directly to\n",
      "[ -f \"$API\" ] && [ -s \"$API\" ] && [ ! -L \"$API\" ] || hold 'qualified official Android35 compilation jar not present'",
      "[ -n \"$API\" ] || hold 'approved Android SDK35 missing locally; downloads forbidden'\n")
    # The successful v0.1 CDN recipe can leave the SDK35 JAR in its PRIVATE Lil Baker scratch.
    # Search ONLY the prior known CDU workspaces, CRC/resource-check each candidate as with
    # the original list above, and NEVER fetch dependencies from the Internet.
    sdk_anchor="  hold 'SDK35 prior jar corrupt; no silent alternate'\ndone\n"
    scratch_sdk = '# Last-known-good v0.1 Lil Baker scratch can hold an official SDK35 jar.\n# This is deliberately a bounded known-location lookup, not a broad filesystem search.\nif [ -z "$API" ]; then\n  for candidate in "$HOME"/GPOS/LilBaker/CDU_TEST_ONE_BUN_*/sdk35/android.jar; do\n    [ -e "$candidate" ] || continue\n    [ -f "$candidate" ] && [ ! -L "$candidate" ] || hold \'prior v0.1 scratch SDK35 candidate unsafe\'\n    if python3 - "$candidate" <<\'GPOS_CHECK_PRIOR_SDK35\'\nimport os,sys,zipfile\nf=sys.argv[1]\nif os.path.getsize(f)<1_000_000:raise SystemExit(40)\nwith zipfile.ZipFile(f) as z:\n if \'android/app/Activity.class\' not in z.namelist() or \'resources.arsc\' not in z.namelist() or z.testzip() is not None:\n  raise SystemExit(41)\nGPOS_CHECK_PRIOR_SDK35\n    then\n      API="$candidate"\n      printf \'FROGGY_REUSE_V01_SCRATCH_SDK35=STRUCTURE_CRC_PASS\\n\'\n      break\n    fi\n    hold \'v0.1 scratch SDK35 failed admission; no silent alternate\'\n  done\nfi\n'
    s=exactly(s,sdk_anchor,sdk_anchor+scratch_sdk)
    # Accept ONLY the canonical Android shared-storage link that Termux normally creates.
    original = 'for parent in "$HOME/GPOS" "$HOME/storage" "$HOME/storage/shared" "$VISIBLE" "$VISIBLE/APKs" "$VISIBLE/APKs/TEST" "$VISIBLE/APKs/TEST/CDUMediaPlayer" "$VISIBLE/Downloads";do'
    modified = '''python3 - "$HOME/storage/shared" <<'GPOS_CHECK_TERMUX_SHARED'
import pathlib,sys
alias=pathlib.Path(sys.argv[1]); primary=pathlib.Path('/storage/emulated/0')
if not (alias.is_symlink() and alias.is_dir() and primary.is_dir() and alias.samefile(primary)):
    raise SystemExit('SHARED_STORAGE_ALIAS_NOT_CANONICAL')
GPOS_CHECK_TERMUX_SHARED
for parent in "$HOME/GPOS" "$HOME/storage" "$VISIBLE" "$VISIBLE/APKs" "$VISIBLE/APKs/TEST" "$VISIBLE/APKs/TEST/CDUMediaPlayer" "$VISIBLE/Downloads";do'''
    s=exactly(s, original, modified)
    if any(x in s for x in ('urllib.request', 'repo.maven.apache.org','dl.google.com/android')):
        raise ValueError('external dependency network code retained')
    if '__GPOS_FROGGY_ZIP_BEGIN__' in s or '__GPOS_FROGGY_ZIP_END__' in s:
        raise ValueError('source still embedded in remote bake recipe')
    if "[ -f \"$TEST_KEY\" ]" not in s or "VERSION_CODE=2" not in s:
        raise ValueError('TEST signer continuity or package version validation lost')
    if "INSTALL=NOT_RUN" not in s:
        raise ValueError('installation gate missing')
    return s

def client(bake_sha: str) -> str:
    return f'''#!/data/data/com.termux/files/usr/bin/bash
# GPOS CDU/Froggy v0.2 - SAME ORIGINAL HANDS PIPE, versioned authenticated payloads.
# No manual Owner downloads; no Google Drive/GitHub/ZIP shuttle; no install.
set -euo pipefail
umask 077
hold(){{ printf 'FROGGY_PIPE_HOLD=%s\\n' "$*" >&2; exit 69; }}
BASE='{BASE}'
DEVICE='gpos-s8-pocketworkshop-20261023'
SOURCE_SHA='{ZIP_SHA}'
BAKE_SHA='{bake_sha}'
K="$HOME/GPOS/Hands/s8.key"
[ -s "$K" ] && [ ! -L "$K" ] || hold 'existing S8 Hands credential missing'
KEY="$(cat "$K")"
[ "${{#KEY}}" = 44 ] || hold 'existing credential format invalid'
for c in curl bash sha256sum unzip python3;do command -v "$c" >/dev/null || hold "existing tool missing $c";done
ROOT="$HOME/GPOS/LilBaker"
[ -d "$ROOT" ] && [ ! -L "$ROOT" ] || hold 'existing private Lil Baker root missing'
WORK="$(mktemp -d "$ROOT/CDU_V02_PIPE_XXXXXXXX")" || hold 'private scratch creation failed'
[ -d "$WORK" ] || hold 'private scratch invalid'
for spec in "bundle|$SOURCE_SHA|source.zip" "bake.sh|$BAKE_SHA|bake.sh";do
  IFS='|' read -r route fingerprint filename <<< "$spec"
  curl --fail --silent --show-error --max-time 90 --max-redirs 0 \\
    -H "x-gpos-hands-device: $DEVICE" -H "x-gpos-hands-key: $KEY" \\
    "$BASE/v02/$route" -o "$WORK/$filename" || hold "authenticated $route unavailable"
  printf '%s  %s\\n' "$fingerprint" "$WORK/$filename" | sha256sum -c --status || hold "$route hash mismatch"
done
unset KEY
unzip -tqq "$WORK/source.zip" || hold 'source ZIP CRC invalid'
bash -n "$WORK/bake.sh" || hold 'delivered native recipe syntax invalid'
bash "$WORK/bake.sh" "$WORK/source.zip"
'''

def edge_module(zip_bytes:bytes, bake:str, cli:str) -> str:
    # safe TS string literal serialization via JSON; no shell interpolation, no credentials
    b64=base64.b64encode(zip_bytes).decode('ascii')
    return ("// PREPARED SOURCE ONLY. DO NOT DEPLOY AFTER THE RECORDED TOOL-SAFETY REFUSAL.\n"
            "// Same pre-existing Supabase function, additive v02 routes, original v01 routes untouched.\n"
            f"export const V02_BUNDLE_B64={json.dumps(b64)};\n"
            f"export const V02_BUNDLE_SHA={json.dumps(ZIP_SHA)};\n"
            f"export const V02_BAKE_SCRIPT={json.dumps(bake)};\n"
            f"export const V02_BAKE_SHA={json.dumps(sha(bake.encode('ascii')))};\n"
            f"export const V02_CLIENT_SCRIPT={json.dumps(cli)};\n"
            f"export const V02_CLIENT_SHA={json.dumps(sha(cli.encode('ascii')))};\n")

def additive_route_patch() -> str:
    # Exact EXISTING v8 router shape; caller inserts import and these cases without
    # changing v0.1 routes, original BUNDLE_B64/BAKE_SCRIPT or auth(req).
    return r'''
// PREPARED / NOT DEPLOYED - original index.ts remains the sole entrypoint.
import { V02_BUNDLE_B64, V02_BUNDLE_SHA, V02_BAKE_SCRIPT,
         V02_BAKE_SHA, V02_CLIENT_SCRIPT, V02_CLIENT_SHA } from "./v02_pipe_module.ts";

// Inside the EXISTING Deno.serve handler, after /health and BEFORE the old /bundle gate:
if (path===PREFIX+"/v02/client.sh") {
  if (await sha256(V02_CLIENT_SCRIPT)!==V02_CLIENT_SHA) return reply("SOURCE_PIN_HOLD\n",503);
  return new Response(V02_CLIENT_SCRIPT,{headers:{"content-type":"text/x-shellscript; charset=utf-8", "cache-control":"no-store", "x-gpos-source-sha256":V02_CLIENT_SHA}});
}
if (path===PREFIX+"/v02/bundle" || path===PREFIX+"/v02/bake.sh") {
  if (!(await auth(req))) return reply("UNAUTHORIZED\n",401);
  if (path===PREFIX+"/v02/bake.sh") {
    if (await sha256(V02_BAKE_SCRIPT)!==V02_BAKE_SHA) return reply("SOURCE_PIN_HOLD\n",503);
    return new Response(V02_BAKE_SCRIPT,{headers:{"content-type":"text/x-shellscript; charset=utf-8", "cache-control":"no-store", "x-gpos-source-sha256":V02_BAKE_SHA}});
  }
  const raw=atob(V02_BUNDLE_B64);
  const bytes=Uint8Array.from(raw,c=>c.charCodeAt(0));
  if (await sha256(bytes)!==V02_BUNDLE_SHA) return reply("SOURCE_PIN_HOLD\n",503);
  return new Response(bytes,{headers:{"content-type":"application/zip", "cache-control":"no-store", "x-gpos-source-sha256":V02_BUNDLE_SHA}});
}
// The existing v0.1 /client.sh /bundle /bake.sh /finish-v5.sh code follows unchanged.
'''

def build(approved:pathlib.Path,out:pathlib.Path,strict=True):
    source,zi=split_one_step(approved.read_bytes(),strict=strict)
    new_bake=adapt_bake(source)
    new_client=client(sha(new_bake.encode('ascii')))
    # Validate both generated scripts, not merely source snippets in a synthetic fixture.
    # Neither executes here; a bash -n error must leave the destination untouched.
    import subprocess
    for label,content in (("v02_bake.sh",new_bake),("v02_client.sh",new_client)):
        checked=subprocess.run(["bash","-n"],input=content,capture_output=True,text=True)
        if checked.returncode:
            raise ValueError(label+" generated shell syntax invalid: "+checked.stderr.strip()[:250])
    outputs={"v02_bundle.zip":zi,"v02_bake.sh":new_bake.encode('ascii'),"v02_client.sh":new_client.encode('ascii'),
             "v02_pipe_module.ts":edge_module(zi,new_bake,new_client).encode('ascii'),
             "v02_additive_routes_review.txt":additive_route_patch().encode('ascii')}
    # Preflight ALL outputs including receipt before any write. Never partially overwrite
    # a previous v0.2 attempt or allow a symlinked output directory.
    names=[*outputs,"v02_prepared_receipt.json"]
    if out.is_symlink(): raise ValueError("unsafe symlinked output directory")
    if out.exists() and not out.is_dir(): raise NotADirectoryError(str(out))
    if out.exists():
        existing=[str(out/n) for n in names if (out/n).exists() or (out/n).is_symlink()]
        if existing: raise FileExistsError("no overwrite (preflight): "+", ".join(existing))
    out.mkdir(parents=True,exist_ok=True)
    for n,b in outputs.items():
        p=out/n
        with p.open('xb') as fp: fp.write(b)
    manifest={"basis_sha256":ONE_SH_SHA,"source_zip_sha256":ZIP_SHA,"source_zip_members":78,"app_package":"com.gpos.mediaplayer.cdu",
              "version_code":2,"signature":"must retain original v0.1 TEST identity","installation":"NOT_RUN",
              "transport":"existing S8 Hands x-gpos-hands-device/key, additive /v02 routes", "deployment":"NOT_RUN_SAFETY_HOLD",
              "generated":{k:{"size":len(v),"sha256":sha(v)} for k,v in outputs.items()}}
    with (out/"v02_prepared_receipt.json").open('x',encoding='utf-8') as fp:
        fp.write(json.dumps(manifest,indent=2)+"\n")
    return manifest

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument('approved_one_step',type=pathlib.Path);ap.add_argument('output_dir',type=pathlib.Path)
    args=ap.parse_args()
    print(json.dumps(build(args.approved_one_step,args.output_dir),indent=2))
