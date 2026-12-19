# GPOS KeyGen — Learning v0.5 Point 6 (Pigeon cues) applied to existing Bakery

**Date:** October 28, 2026 (Toronto). **Type:** source-only, isolated source mutation and actual source-contract tests; no live function deployment, no phone action or installation. **Authority:** Owner asked to review the seven existing lessons, choose one and implement it; previous Owner stop on new `.py` deliveries and GitHub preserved.

## 🍺 In beer English
Our brewery kept reaching for an old recipe even though we already knew it jammed the machine. This repair makes a corrected Bakery source copy **check its recipe before starting work**. If it sees the old alignment command or obsolete Android 9 verification rules, it refuses to bake instead of wasting another batch. The protected current phone installation stays untouched.

## Exact lesson and production seam
- **Selected:** Point 6, *Pigeon navigation / multiple cues and source currentness*. Original Learning v0.5 lesson remains **PENDING**, not globally approved.
- **Not selected:** Point 5 (bacterial/modular handoff contracts), already integrated for LAB06 source-to-native handoff Oct 26. Repeating Point 5 would duplicate past work.
- **Engineering placement:** existing KeyGen Lil Baker **LAB05 descendant** source packet, the parent recipe used in the LAB06 lineage. No new factory or separate deploy agent.
- **Known live divergence:** `gpos-s8-keygen-lilbaker-v1` was retrieved **read-only** from connected Supabase and its v7 embedded builder SHA `8a36f8fdb705633b68e05bfa40798455a50b6c0d9591944e06fecc4bf2f61f9e` still contains `zipalign -f 4`, brittle `sdkVersion:'28'` badging acceptance and v2-only signature acceptance. It is NOT the later modified LAB05 source; do not overwrite LAB05/LAB06 with old v7.

## Genuine source and surgery
- **Protected input:** exact LAB05 embedded builder SHA256 `01340c27de65b426b3177701fd042d014e955bed1b99377f87fbcaf6911e1972`, extracted from existing pinned `GPOS_KeyMaker_LAB05_Compact_Temp_S8_Baker_2026-10-26.py`. It already contains the repaired `zipalign -f -p 4`, constrained API28 `apksigner` verification and a binary-manifest SDK call; no code reimplementing the crypto engine.
- **One addition:** `lesson6_pigeon_cues`, a read-only AST source-admission check embedded in the existing builder copy, invoked immediately after argument parsing and **before any build output creation**. Checks exact executable zipalign CLI flags, official apksigner API28 verification bounds, actual binary-manifest check, and v2/v3 admissibility. Refuses missing, malformed, contradictory and duplicated instructions.
- **Candidate SHA256:** `b38462bb1d2378d58c065348aacd6ded21ebebef1ef7550e47df11474c691bf9`. Original source and installed KeyGen LAB06 remain unchanged.
- **Deliverable:** `GPOS_KeyGen_Point6_Pigeon_Cues_Bakery_Surgical.patch` plus the source-level test receipt. **No `.py` file delivered or requested from Grandma.** All scratch Python source copies remain private to this isolated sandbox, not installed or uploaded for Owner execution.

## What ran — actual tests
**11/11 PASS**: corrected candidate recognized; exact LAB05 predecessor recognized; actual older archived Oct24 LAB04 source rejected; restored obsolete `zipalign -f 4` rejected; missing Android9 verification bounds rejected; removed v3 acceptance rejected; missing binary manifest check rejected; missing main rejected; malformed syntax rejected; duplicated alignment invocation rejected; gate confirmed before work. All tests are **host Python AST/source-contract tests**, not official Android 9 APK signing.

## Independent review (methods, not fictitious operators)
- **Gertruda/Dobby provenance:** recovered protected packaged recipe by exact embedded SHA, compared source roles and known live v7 readback.
- **Jenny/Lil Baker engineering:** narrow source patch, no new APK, key, UI or delivery lane.
- **Donkey negative QA:** deliberately reintroduced old failures and checked refusal, 11/11.
- **Farnsworth/Marusya adjudication:** source-only evidence; rejected the false implication that an embedded hash proves source is *current*. LIVE v7 still outdated. Actual independent human juror or autonomous Bullies agent **not** invoked or claimed.

## Limits / next real step
**YELLOW source candidate, ORANGE live-factory continuity, PURPLE production signer/install/release HOLD.** Neither the active Supabase Lil Baker endpoint nor Grandma's installed source was patched. This gate cannot independently prove external **CURRENT** authority; two stale agreeing copies still demand a current owner-approved reference. Do not publish it as global Learning v0.5 policy, don't treat 11 AST tests as Android runtime QA, and do not repeat Disposable Teen Android v2/v3 signing already proven on a different earlier path.

**Next GPOS action, when the live recipe update is separately approved:** reconcile v7 server source vs newer LAB05/LAB06 descendants and the already-known Oct25 repairs; integrate the guard into the **one canonical current Bakery route** with exact-hash admission and rollback snapshot, then run **one bounded official Android APK-signing check** using existing local tools. No new owner-facing Python files, GitHub, installation or permanent credentials without distinct authorization. If unable, mark HOLD rather than inventing a test success.

## BONE WATCH / MINING FINDINGS
Reused candidate: `PIGEON CUES` source SHA and archive validity do not establish currentness, and several old agreeing recipe copies can all contain the same known defect. Proposed reusable admission rule: check the exact executable tool interface and current source authority before a bake. **No new Bone/XP** assigned.

---

## Source-only surgical patch (protected original unchanged)

```diff
--- LAB05/protected_exact_builder_sha_01340c27
+++ LAB05/Point6_source-only_candidate
@@ -258,6 +258,58 @@
             out.writestr(name,z.read(info))
     return dest
 
+def lesson6_pigeon_cues(recipe=None):
+    """Pigeon lesson 6: reject superseded Bakery interface routes before work.
+
+    Crosschecks executable CLI, Android9 validator shape and source provenance.
+    This is NOT external current-authority proof, production signing or release.
+    """
+    import ast
+    candidate=Path(recipe) if recipe is not None else Path(__file__)
+    if candidate.is_symlink() or not candidate.is_file():
+        raise Hold('LESSON6_MISSING_OR_UNTRUSTED_RECIPE')
+    try:
+        code=candidate.read_text(encoding='utf-8')
+        tree=ast.parse(code)
+    except (OSError,UnicodeError,SyntaxError) as ex:
+        raise Hold('LESSON6_UNREADABLE_RECIPE') from ex
+    # Don't trust a source SHA on its own. The historical v7 had a perfectly
+    # matching SHA but used a known-incompatible helper command.
+    def commands(tool):
+        found=[]
+        for c in ast.walk(tree):
+            if not isinstance(c,ast.Call) or not isinstance(c.func,ast.Name) or c.func.id!='run' or not c.args:
+                continue
+            arg=c.args[0]
+            if not isinstance(arg,ast.List) or not arg.elts:continue
+            first=arg.elts[0]
+            if not (isinstance(first,ast.Subscript) and isinstance(first.value,ast.Name)
+                    and first.value.id=='tools' and isinstance(first.slice,ast.Constant)
+                    and first.slice.value==tool):continue
+            found.append([i.value if isinstance(i,ast.Constant) else None for i in arg.elts[1:]])
+        return found
+    z=commands('zipalign')
+    if len(z)!=1 or z[0][:3]!=['-f','-p','4']:
+        raise Hold('LESSON6_SUPERSEDED_ZIPALIGN_ROUTE')
+    signatures=commands('apksigner')
+    verified=[x for x in signatures if x and x[0]=='verify']
+    if len(verified)!=1 or verified[0][:5]!=['verify','--min-sdk-version','28','--max-sdk-version','28']:
+        raise Hold('LESSON6_SUPERSEDED_API28_VERIFY_ROUTE')
+    manifests=[x for x in commands('aapt2') if x[:2]==['dump','xmltree']]
+    if len(manifests)!=1 or manifests[0][3]!='AndroidManifest.xml':
+        raise Hold('LESSON6_BINARY_MANIFEST_CHECK_ABSENT')
+    main=next((n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='main'),None)
+    if main is None:raise Hold('LESSON6_MAIN_MISSING')
+    # The statement must actually use the SDK and both valid v2/v3 outcomes.
+    main_source=ast.get_source_segment(code,main) or ''
+    sig_patterns=[n.value for n in ast.walk(main) if isinstance(n,ast.Constant) and isinstance(n.value,str)]
+    if not any('v2 scheme' in p and 'v3 scheme' in p for p in sig_patterns):
+        raise Hold('LESSON6_V3_ACCEPTANCE_MISSING')
+    if 'minSdkVersion' not in main_source or 'manifest_xml' not in main_source:
+        raise Hold('LESSON6_SDK_SOURCE_NOT_CONNECTED')
+    return {'route':'LAB05-derived source-only', 'point':6,
+        'zipalign':'-f -p 4', 'api28_verify':'v2 or v3', 'owner_gate':'HOLD'}
+
 def main():
     ap=argparse.ArgumentParser(description=__doc__)
     ap.add_argument('--project',required=True,help='Existing full key-maker-android project root (never modified)')
@@ -267,6 +319,7 @@
     ap.add_argument('--allow-androidx-download',action='store_true',help='Allow ONE official HTTPS AndroidX AAR fetch; no GitHub')
     ap.add_argument('--preflight-only',action='store_true')
     args=ap.parse_args()
+    lesson6_pigeon_cues()  # fail BEFORE creating build outputs
     project=Path(args.project).expanduser().resolve();out=Path(args.out).expanduser().resolve()
     report={'product':'GPOS Universal Key Maker','lane':'lab05-compact','appId':APP_ID,'versionCode':5,
         'apiMin':28,'apiTarget':35,'originalIconPreserved':True,'originalAppUnmodified':True,

```

## Machine test receipt

```json
{
  "schema": "gpos.keygen.lesson6.source_guard/1",
  "date_local": "2026-10-28 America/Toronto",
  "selected": "Existing Learning Runtime v0.5 Point 6 \u2014 Pigeon Navigation / currentness and multi-cue verification",
  "previously_applied": "Point 5 to LAB06 (do not repeat)",
  "recovered_existing_lab05_source_sha256": "01340c27de65b426b3177701fd042d014e955bed1b99377f87fbcaf6911e1972",
  "known_live_relay_v7_source_sha256": "8a36f8fdb705633b68e05bfa40798455a50b6c0d9591944e06fecc4bf2f61f9e",
  "candidate_source_sha256": "b38462bb1d2378d58c065348aacd6ded21ebebef1ef7550e47df11474c691bf9",
  "historical_source_sha256": "89640defb24ae133b527111f216d33eff8bf3cc5e09ab08d1072b742451b9127",
  "source_only_guard_tests": {
    "corrected builder admitted": {
      "result": "PASS",
      "expected": "PASS",
      "passed": true
    },
    "older original Lab05 source accepted as known same contract": {
      "result": "PASS",
      "expected": "PASS",
      "passed": true
    },
    "historical -f 4 blocked": {
      "result": "LESSON6_SUPERSEDED_ZIPALIGN_ROUTE",
      "expected": "LESSON6_SUPERSEDED_ZIPALIGN_ROUTE",
      "passed": true
    },
    "regression to old zipalign blocked": {
      "result": "LESSON6_SUPERSEDED_ZIPALIGN_ROUTE",
      "expected": "LESSON6_SUPERSEDED_ZIPALIGN_ROUTE",
      "passed": true
    },
    "API28 verify bounds removed blocked": {
      "result": "LESSON6_SUPERSEDED_API28_VERIFY_ROUTE",
      "expected": "LESSON6_SUPERSEDED_API28_VERIFY_ROUTE",
      "passed": true
    },
    "v3 acceptance removed blocked": {
      "result": "LESSON6_V3_ACCEPTANCE_MISSING",
      "expected": "LESSON6_V3_ACCEPTANCE_MISSING",
      "passed": true
    },
    "binary manifest call removed blocked": {
      "result": "LESSON6_BINARY_MANIFEST_CHECK_ABSENT",
      "expected": "LESSON6_BINARY_MANIFEST_CHECK_ABSENT",
      "passed": true
    },
    "missing main blocked": {
      "result": "LESSON6_MAIN_MISSING",
      "expected": "LESSON6_MAIN_MISSING",
      "passed": true
    },
    "broken syntax blocked": {
      "result": "LESSON6_UNREADABLE_RECIPE",
      "expected": "LESSON6_UNREADABLE_RECIPE",
      "passed": true
    },
    "duplicate zipalign blocked": {
      "result": "LESSON6_SUPERSEDED_ZIPALIGN_ROUTE",
      "expected": "LESSON6_SUPERSEDED_ZIPALIGN_ROUTE",
      "passed": true
    },
    "source-order preflight before work": {
      "result": "PASS",
      "expected": "PASS",
      "passed": true
    }
  },
  "checks_passed": 11,
  "original_preserved": true,
  "updated_live_relay": false,
  "updated_grandma": false,
  "no_python_downloads_to_owner": true,
  "limited_evidence": "AST source-cue checks only; no live run; no independent source authority; Learning Runtime candidate remains PENDING",
  "next_action": "When exact CURRENT route and Owner deployment permission are reconciled, integrate guarded copy into existing active Bakery without new standalone script."
}

```
