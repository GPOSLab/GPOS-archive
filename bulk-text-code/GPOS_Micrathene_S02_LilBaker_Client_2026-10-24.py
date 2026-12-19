#!/usr/bin/env python3
"""GPOS Micrathene S02 — S8 Lil Baker ingredient receiver, no GitHub or manual ZIP.

Bounded, Owner-invoked build using the already supplied local Android oven.
Never installs, publishes, overwrites product files, or uses KeyGen signer.
"""
import base64
import hashlib
import io
import json
import os
import pathlib
import secrets
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
import zipfile

BASE = "https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-micrathene-lilbaker-v1"
DEVICE = "gpos-s8-pocketworkshop-20261023"
PACKAGE_SHA = "92d7f5cc3504ded6a43b56de905809d19496bfe8755bf8912f9ed2c0f82fdf48"
PREFIX = "Micrathene_Local_Slice02_2026-10-24/"
PACKAGE_ID = "com.gpos.micrathene.local"
EXPECTED = {'Micrathene_Local_Slice02_2026-10-24/CHEF_BRIEFING_CARD.md': '7341b0bff8f42cd26b255a4def0a8a4d1e03938fbd22a7e0eb8d2b82d2f97a16', 'Micrathene_Local_Slice02_2026-10-24/MICRATHENE_OWL_PROVISIONAL_512.png': 'd1549632b5791f98adfbee00604d2cf375c91ee829763d41849b0d4fb0244a16', 'Micrathene_Local_Slice02_2026-10-24/README.txt': '1544b80b5fe8d859e9d8c230973bb3671292c104ab2f1deb9db1d34fea556551', 'Micrathene_Local_Slice02_2026-10-24/S02_ACCEPTANCE_RECEIPT.json': '02961d21cd9f9909aef9061df32df3c66edb3e76ea6192491160567ccd866e2c', 'Micrathene_Local_Slice02_2026-10-24/SHA256SUMS.txt': '7c08b7225a9bb449503a0adfcea2483d6e4bd6dc245a7623adc37e29f1300e2c', 'Micrathene_Local_Slice02_2026-10-24/app/src/main/AndroidManifest.xml': 'e38966bca326c3da0198eccc030ac0fcab40d6c4cb55781661a056a2ea813884', 'Micrathene_Local_Slice02_2026-10-24/app/src/main/java/com/gpos/micrathene/local/ControlLayoutPolicy.java': '98655bbd61067848fe55b216cf537ed039b54fc35fbda7cd0829f286cd70251d', 'Micrathene_Local_Slice02_2026-10-24/app/src/main/java/com/gpos/micrathene/local/MainActivity.java': '93d3130db66d75c07757ad1f53a9613432c3a0166b50ebee8299f4102a44da20', 'Micrathene_Local_Slice02_2026-10-24/app/src/main/java/com/gpos/micrathene/local/UrlRule.java': 'ef1c1809416845a56def3780b2d42f6684508d92a2f512a174dc5a87fcd3da2f', 'Micrathene_Local_Slice02_2026-10-24/app/src/main/res/mipmap-hdpi/ic_launcher.png': 'e91e28fbfd3be900fb0decac8b3e0ede44a17513210af424e0032b510261ef4a', 'Micrathene_Local_Slice02_2026-10-24/app/src/main/res/mipmap-mdpi/ic_launcher.png': '2abadfd29173c05c4a768090852b5ffdfdf734485c141cb19477f2246596a232', 'Micrathene_Local_Slice02_2026-10-24/app/src/main/res/mipmap-xhdpi/ic_launcher.png': 'ed9fb63e2d28604805bd0e325e325b3408a51b841dbf0e719dde50f399d61ff7', 'Micrathene_Local_Slice02_2026-10-24/app/src/main/res/mipmap-xxhdpi/ic_launcher.png': '652962ce0120c0ceeede39ae2c1da17b3695f68d8ade4387d4bb417d30071fee', 'Micrathene_Local_Slice02_2026-10-24/app/src/main/res/mipmap-xxxhdpi/ic_launcher.png': '330b558801b64ea8023c98bff1be526a4dbb1afd0ca4b6e92150b4dac9072887', 'Micrathene_Local_Slice02_2026-10-24/build-local.sh': '5c3b9c86db8784905e1b99b4c906c6aa4a1be746f4d720d84b4f67f93f31d2b6', 'Micrathene_Local_Slice02_2026-10-24/tests/ControlLayoutPolicyTest.java': 'ce83c06ce7f8f3115a323f4d3a10e7bf8a796c4135b939e3d1e8cc4e87e0c75d', 'Micrathene_Local_Slice02_2026-10-24/tests/LayoutFuzzAudit.java': '43a6a3960369e78e66d18c2b136fb6faa79ec97b83b5242ca186707100c388df', 'Micrathene_Local_Slice02_2026-10-24/tests/UrlRuleTest.java': 'c5aa4441af906f9a81c876c95b02737602be36528b020ebc4ea52579f1d8cf39', 'Micrathene_Local_Slice02_2026-10-24/tests/run-host-tests.sh': '50475b8bc4a9e1405427b0ff8eabdfc3b32a84408d23cf8f239b58b726cf3cfe'}
BAKE_SCRIPT_BASE64 = "IyEvZGF0YS9kYXRhL2NvbS50ZXJtdXgvZmlsZXMvdXNyL2Jpbi9iYXNoCiMgR1BPUy9QT0NLRVQgQkFLRVJZIOKAlCBNSUNSQVRIRU5FIExPQ0FMIEFORFJPSUQgT1ZFTiwgUjAxLgojIEV4aXN0aW5nIHBob25lIHRvb2xzIG9ubHkuIE5vIGRvd25sb2FkcywgR2l0SHViLCBHcmFkbGUsIFdpbmRvd3MsIG9yIGluc3RhbGxzLgojIERlYnVnIGtleSBpcyB1bmlxdWUgdG8gTWljcmF0aGVuZSBhbmQgTkVWRVIgYSBLZXlHZW4gcHJvZHVjdGlvbiBzaWduZXIuCnNldCAtRWV1byBwaXBlZmFpbApST09UPSIkKGNkICIkKGRpcm5hbWUgIiR7QkFTSF9TT1VSQ0VbMF19IikiICYmIHB3ZCkiClBST0pFQ1Q9IiRST09UL01pY3JhdGhlbmVfUzAyIgpTUkM9IiRQUk9KRUNUL2FwcC9zcmMvbWFpbiIKQVBQSUQ9J2NvbS5ncG9zLm1pY3JhdGhlbmUubG9jYWwnClBIQVNFPSdhZG1pc3Npb24nCmZhaWwoKXsgZWNobyAiSE9MRCAvICRQSEFTRTogJCoiID4mMjsgZXhpdCAyMDsgfQp0cmFwICdyYz0kPzsgZWNobyAiSE9MRCAvIHBoYXNlPSRQSEFTRSAvIGV4aXQ9JHJjIC8gbm8gaW5zdGFsbCBwZXJmb3JtZWQiID4mMicgRVJSCltbIC1mICIkUFJPSkVDVC9TSEEyNTZTVU1TLnR4dCIgXV0gfHwgZmFpbCAnUzAyIHNvdXJjZSBtYW5pZmVzdCBhYnNlbnQnCigKIGNkICIkUFJPSkVDVCIKIHNoYTI1NnN1bSAtYyBTSEEyNTZTVU1TLnR4dCA+L2Rldi9udWxsCikgfHwgZmFpbCAnUzAyIHNvdXJjZSBkaWZmZXJzIGZyb20gcHJldmlvdXNseSB2ZXJpZmllZCBwYWNrYWdlOyBvcmlnaW5hbCBwcm90ZWN0ZWQnCmVjaG8gJ0xJTkUgUDogcHJvdGVjdGVkIFMwMiAxOC8xOCBzb3VyY2UgbWFuaWZlc3QgYWNjZXB0ZWQnClBIQVNFPSd0b29sIGFkbWlzc2lvbicKZm9yIHRvb2wgaW4gamF2YWMgYWFwdDIgZDggemlwYWxpZ24gYXBrc2lnbmVyIHppcCBrZXl0b29sIHNoYTI1NnN1bTsgZG8KIGNvbW1hbmQgLXYgIiR0b29sIiA+L2Rldi9udWxsIDI+JjEgfHwgZmFpbCAiZXhpc3RpbmcgbG9jYWwgJHRvb2wgZXhlY3V0YWJsZSBub3QgZm91bmQ7IG5vIGluc3RhbGxzIGF0dGVtcHRlZCIKZG9uZQpsb2NhdGVfYW5kcm9pZF9qYXIoKXsKIGlmIFtbIC1uICIke0FORFJPSURfSkFSOi19IiAmJiAtZiAiJEFORFJPSURfSkFSIiBdXTsgdGhlbiBwcmludGYgJyVzXG4nICIkQU5EUk9JRF9KQVIiOyByZXR1cm4gMDsgZmkKIGxvY2FsIHJvb3QgY2FuZGlkYXRlCiBmb3Igcm9vdCBpbiAiJHtBTkRST0lEX0hPTUU6LX0iICIke0FORFJPSURfU0RLX1JPT1Q6LX0iICIkSE9NRS9HUE9TIiAiJEhPTUUvYW5kcm9pZC1zZGsiICIkSE9NRS8uYW5kcm9pZCIgIiR7UFJFRklYOi19L3NoYXJlIiAiJHtQUkVGSVg6LX0vb3B0IjsgZG8KICBbWyAtbiAiJHJvb3QiICYmIC1kICIkcm9vdCIgXV0gfHwgY29udGludWUKICBjYW5kaWRhdGU9IiQoZmluZCAiJHJvb3QiIC1tYXhkZXB0aCA4IC10eXBlIGYgLW5hbWUgYW5kcm9pZC5qYXIgLXByaW50IC1xdWl0IDI+L2Rldi9udWxsIHx8IHRydWUpIgogIGlmIFtbIC1uICIkY2FuZGlkYXRlIiBdXTsgdGhlbiBwcmludGYgJyVzXG4nICIkY2FuZGlkYXRlIjsgcmV0dXJuIDA7IGZpCiBkb25lCiByZXR1cm4gMQp9ClNESz0iJChsb2NhdGVfYW5kcm9pZF9qYXIpIiB8fCBmYWlsICdleGlzdGluZyBhbmRyb2lkLmphciBub3QgbG9jYXRlZCBpbiBrbm93biBsb2NhbCBHUE9TL1NESyBwYXRoczsgbm8gZG93bmxvYWQgYXR0ZW1wdGVkJwplY2hvICJMSU5FIFA6IHVzaW5nIGV4aXN0aW5nIGFuZHJvaWQuamFyOiAkU0RLIgpQSEFTRT0nd29ya3NwYWNlJwpCQVNFPSIkSE9NRS9HUE9TL01pY3JhdGhlbmUvTG9jYWxCdWlsZHMiCm1rZGlyIC1wICIkQkFTRSIKV09SSz0iJChta3RlbXAgLWQgIiRCQVNFL1MwMi1SMDEuWFhYWFhYWFgiKSIgfHwgZmFpbCAndW5hYmxlIHRvIHJlc2VydmUgbmV3IGNsZWFuIHdvcmsgZm9sZGVyJwpta2RpciAtcCAiJFdPUksvY2xhc3NlcyIgIiRXT1JLL2RleCIKZWNobyAiTE9DQUwgQlVJTEQgRk9MREVSOiAkV09SSyIKUEhBU0U9J3Jlc291cmNlIHBhY2thZ2luZycKYWFwdDIgY29tcGlsZSAtLWRpciAiJFNSQy9yZXMiIC1vICIkV09SSy9yZXMuemlwIgphYXB0MiBsaW5rIC1vICIkV09SSy9yZXMtYmFzZS5hcGsiIC1JICIkU0RLIiBcCiAtLW1hbmlmZXN0ICIkU1JDL0FuZHJvaWRNYW5pZmVzdC54bWwiIC1SICIkV09SSy9yZXMuemlwIiBcCiAtLW1pbi1zZGstdmVyc2lvbiAyOCAtLXRhcmdldC1zZGstdmVyc2lvbiAyOApQSEFTRT0nSmF2YSBjb21waWxlcicKbWFwZmlsZSAtZCAnJyBTT1VSQ0VTIDwgPChmaW5kICIkU1JDL2phdmEiIC10eXBlIGYgLW5hbWUgJyouamF2YScgLXByaW50MCkKW1sgJHsjU09VUkNFU1tAXX0gLWd0IDAgXV0gfHwgZmFpbCAnbm8gSmF2YSBzb3VyY2UgZm91bmQnCmphdmFjIC1lbmNvZGluZyBVVEYtOCAtc291cmNlIDggLXRhcmdldCA4IC1jcCAiJFNESyIgLWQgIiRXT1JLL2NsYXNzZXMiICIke1NPVVJDRVNbQF19IgpQSEFTRT0nRDggZGV4IGNvbXBpbGVyJwptYXBmaWxlIC1kICcnIENMQVNTRVMgPCA8KGZpbmQgIiRXT1JLL2NsYXNzZXMiIC10eXBlIGYgLW5hbWUgJyouY2xhc3MnIC1wcmludDApCltbICR7I0NMQVNTRVNbQF19IC1ndCAwIF1dIHx8IGZhaWwgJ2phdmFjIHByb2R1Y2VkIG5vIGNsYXNzIGZpbGVzJwpkOCAtLW1pbi1hcGkgMjggLS1saWIgIiRTREsiIC0tb3V0cHV0ICIkV09SSy9kZXgiICIke0NMQVNTRVNbQF19IgpbWyAtcyAiJFdPUksvZGV4L2NsYXNzZXMuZGV4IiBdXSB8fCBmYWlsICdubyBjbGFzc2VzLmRleCBwcm9kdWNlZCcKUEhBU0U9J0FQSyBhc3NlbWJseScKY3AgIiRXT1JLL3Jlcy1iYXNlLmFwayIgIiRXT1JLL3Vuc2lnbmVkLmFwayIKKGNkICIkV09SSy9kZXgiICYmIHppcCAtcSAtaiAiJFdPUksvdW5zaWduZWQuYXBrIiBjbGFzc2VzLmRleCkKUEhBU0U9J0FQSyBhbGlnbm1lbnQnCnppcGFsaWduIC1mIC1wIDQgIiRXT1JLL3Vuc2lnbmVkLmFwayIgIiRXT1JLL2FsaWduZWQuYXBrIgp6aXBhbGlnbiAtYyAtdiA0ICIkV09SSy9hbGlnbmVkLmFwayIgPi9kZXYvbnVsbApQSEFTRT0nZGlzcG9zYWJsZSBNaWNyYXRoZW5lLW9ubHkgZGVidWcgc2lnbmVyJwpTSUdORVJESVI9IiRIT01FL0dQT1MvTWljcmF0aGVuZS9EZWJ1Z1NpZ25lciIKbWtkaXIgLXAgIiRTSUdORVJESVIiCmNobW9kIDcwMCAiJFNJR05FUkRJUiIKS0VZPSIkU0lHTkVSRElSL21pY3JhdGhlbmUtbGFiLWRlYnVnLmprcyIKaWYgW1sgISAtZiAiJEtFWSIgXV07IHRoZW4KIGVjaG8gJ0NyZWF0aW5nIE1pY3JhdGhlbmUtb25seSBMQUIgZGVidWcgc2lnbmVyOyBub3QgYSBwZXJtYW5lbnQgcHJvZHVjdC9LZXlHZW4ga2V5LicKIGtleXRvb2wgLWdlbmtleXBhaXIgLW5vcHJvbXB0IC1rZXlzdG9yZSAiJEtFWSIgLXN0b3JlcGFzcyBhbmRyb2lkIFwKICAta2V5cGFzcyBhbmRyb2lkIC1hbGlhcyBtaWNyYXRoZW5lX2xhYiAta2V5YWxnIFJTQSAta2V5c2l6ZSAyMDQ4IFwKICAtdmFsaWRpdHkgMzY1MCAtZG5hbWUgJ0NOPU1pY3JhdGhlbmUgTG9jYWwgRGVidWcsT1U9R1BPUyBMQUIsTz1HUE9TLEM9Q0EnID4vZGV2L251bGwKIGNobW9kIDYwMCAiJEtFWSIKZmkKa2V5dG9vbCAtbGlzdCAta2V5c3RvcmUgIiRLRVkiIC1zdG9yZXBhc3MgYW5kcm9pZCAtYWxpYXMgbWljcmF0aGVuZV9sYWIgPi9kZXYvbnVsbCB8fCBmYWlsICdleGlzdGluZyBsYWIgc2lnbmVyIGNvdWxkIG5vdCBiZSB2ZXJpZmllZDsgbm90IG92ZXJ3cml0dGVuJwpQSEFTRT0nZGVidWcgQVBLIHNpZ25pbmcnCkFQSz0iJFdPUksvTWljcmF0aGVuZS1Mb2NhbC1TMDItUjAxLURFQlVHLmFwayIKYXBrc2lnbmVyIHNpZ24gLS1rcyAiJEtFWSIgLS1rcy1rZXktYWxpYXMgbWljcmF0aGVuZV9sYWIgXAogLS1rcy1wYXNzIHBhc3M6YW5kcm9pZCAtLWtleS1wYXNzIHBhc3M6YW5kcm9pZCAtLW91dCAiJEFQSyIgIiRXT1JLL2FsaWduZWQuYXBrIgphcGtzaWduZXIgdmVyaWZ5IC0tdmVyYm9zZSAtLXByaW50LWNlcnRzICIkQVBLIiA+ICIkV09SSy9TSUdOQVRVUkVfVkVSSUZZLnR4dCIKW1sgLXMgIiRBUEsiIF1dIHx8IGZhaWwgJ2RlYnVnIEFQSyBtaXNzaW5nJwpQSEFTRT0nbGluZSBBIGxvY2FsIGFydGlmYWN0IHdpdG5lc3MnCnNoYTI1NnN1bSAiJEFQSyIgPiAiJFdPUksvQVBLX1NIQTI1Ni50eHQiCmlmIGNvbW1hbmQgLXYgYWFwdCA+L2Rldi9udWxsIDI+JjE7IHRoZW4KIGFhcHQgZHVtcCBiYWRnaW5nICIkQVBLIiA+ICIkV09SSy9QQUNLQUdFX0lORk8udHh0IgogZ3JlcCAtRiAicGFja2FnZTogbmFtZT0nJEFQUElEJyIgIiRXT1JLL1BBQ0tBR0VfSU5GTy50eHQiID4vZGV2L251bGwgfHwgZmFpbCAncGFja2FnZSBpZGVudGl0eSBkaWZmZXJzOyBETyBOT1QgSU5TVEFMTCcKZWxzZQogZWNobyAiUGFja2FnZSBpZGVudGl0eSAkQVBQSUQgZGVjbGFyZWQgaW4gcHJvdGVjdGVkIFMwMiBtYW5pZmVzdDsgaW5zdGFsbGVkIEFBUFQgcGFja2FnZSBtZXRhZGF0YSBpbnNwZWN0aW9uIHVuYXZhaWxhYmxlIiA+ICIkV09SSy9QQUNLQUdFX0lORk9fSE9MRC50eHQiCmZpCmVjaG8gJy0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLScKZWNobyAnUzAyIExPQ0FMIEFQSyBCVUlMVCBBTkQgREVCVUctU0lHTkVEOyBOT1QgSU5TVEFMTEVEJwplY2hvICJBUEs6ICRBUEsiCmNhdCAiJFdPUksvQVBLX1NIQTI1Ni50eHQiCmVjaG8gJ0xJTkUgQTogQVBLIHNpZ25hdHVyZSB2ZXJpZmllZDsgQW5kcm9pZCA5IGRldmljZSBpbnRlcmFjdGlvbiByZW1haW5zIE9XTkVSIEhPTEQnCmVjaG8gJ05laXRoZXIgTWVkaWEgUGxheWVyIG5vciBLZXlHZW4gd2FzIGFjY2Vzc2VkIG9yIG1vZGlmaWVkLicK"
BAKE_SCRIPT_SHA = "72ef73b139e2189e8440df58593f76322941d113269b6f9f8bad85c36dfe8a48"
MAX_DOWNLOAD_BYTES = 400000
MAX_UNCOMPRESSED_BYTES = 8000000
HOME = pathlib.Path.home()


class Hold(Exception):
    pass


def sha(data):
    return hashlib.sha256(data).hexdigest()


def report(message):
    print("MICRATHENE_LIL_BAKER: " + str(message), flush=True)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise Hold("UNEXPECTED_SERVER_REDIRECT")


def source_get(key):
    req = urllib.request.Request(BASE + "/bundle", headers={
        "x-gpos-hands-device": DEVICE, "x-gpos-hands-key": key,
        "User-Agent": "GPOS-Micrathene-LilBaker-S02/1"}, method="GET")
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=45) as response:
        if response.status != 200:
            raise Hold("SERVER_RESPONSE_NOT_200")
        if response.headers.get("x-gpos-source-sha256") != PACKAGE_SHA:
            raise Hold("SERVER_SOURCE_HASH_HEADER_MISMATCH")
        payload = response.read(MAX_DOWNLOAD_BYTES + 1)
        if len(payload) > MAX_DOWNLOAD_BYTES:
            raise Hold("SOURCE_DOWNLOAD_OVER_LIMIT")
        return payload


def extract_checked(payload, temporary):
    if sha(payload) != PACKAGE_SHA:
        raise Hold("SOURCE_ARCHIVE_CHANGED")
    if not zipfile.is_zipfile(io.BytesIO(payload)):
        raise Hold("SOURCE_NOT_ZIP")
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        files = [info for info in archive.infolist() if not info.is_dir()]
        actual = [info.filename for info in files]
        if len(files) != len(EXPECTED) or len(set(actual)) != len(actual) or set(actual) != set(EXPECTED):
            raise Hold("EXACT_SOURCE_FILE_SET_MISMATCH")
        if sum(info.file_size for info in files) > MAX_UNCOMPRESSED_BYTES:
            raise Hold("UNCOMPRESSED_SOURCE_TOO_LARGE")
        for info in files:
            name = info.filename
            rel = pathlib.PurePosixPath(name)
            if (not name.startswith(PREFIX) or name.startswith("/") or "\\" in name
                    or any(p in ("", ".", "..") for p in rel.parts)
                    or (info.external_attr >> 16) & 0o170000 == 0o120000):
                raise Hold("UNSAFE_SOURCE_ARCHIVE_ENTRY")
            contents = archive.read(info)
            if sha(contents) != EXPECTED[name]:
                raise Hold("SOURCE_MEMBER_HASH_MISMATCH: " + name)
            path = temporary.joinpath(*rel.parts)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as dest:
                dest.write(contents)
    # Check manifest syntax and file map through its trusted original content.
    root = temporary / PREFIX.rstrip("/")
    sha_file = root / "SHA256SUMS.txt"
    for line in sha_file.read_text(encoding="utf-8").splitlines():
        expected, sep, rel = line.partition("  ")
        if not sep or not rel or rel.startswith("/") or ".." in pathlib.PurePosixPath(rel).parts:
            raise Hold("INVALID_SOURCE_CHECKSUM_MANIFEST")
        candidate = root.joinpath(*pathlib.PurePosixPath(rel).parts)
        if not candidate.is_file() or sha(candidate.read_bytes()) != expected:
            raise Hold("INTERNAL_MANIFEST_DISAGREEMENT")
    report("ORIGINAL_SOURCE_FILES_VERIFIED=" + str(len(files)))


def tree_matches(stage):
    root = stage / PREFIX.rstrip("/")
    if not root.is_dir() or stage.is_symlink():
        return False
    actual = set()
    for file in stage.rglob("*"):
        if file.is_symlink():
            return False
        if file.is_file():
            relative = file.relative_to(stage).as_posix()
            actual.add(relative)
            if EXPECTED.get(relative) != sha(file.read_bytes()):
                return False
    return actual == set(EXPECTED)


def stage(payload):
    base = HOME / "GPOS" / "Micrathene" / "LilBaker" / "Ingredients"
    base.mkdir(parents=True, exist_ok=True)
    fixed = base / ("S02-" + PACKAGE_SHA[:12])
    if fixed.exists():
        if not tree_matches(fixed):
            raise Hold("EXISTING_SOURCE_DIFFERENT_NO_OVERWRITE")
        report("SOURCE_STAGE_REUSED_AND_VERIFIED")
        return fixed
    temporary = base / (".incoming-" + secrets.token_hex(9))
    temporary.mkdir(mode=0o700)
    try:
        extract_checked(payload, temporary)
        if not tree_matches(temporary):
            raise Hold("STAGED_TREE_INCOMPLETE")
        if fixed.exists():
            raise Hold("SOURCE_STAGE_CONCURRENT_CONFLICT")
        temporary.rename(fixed)
        report("SOURCE_STAGE_COMMITTED_NEW")
        return fixed
    except BaseException:
        if temporary.exists():
            shutil.rmtree(temporary)
        raise


def build(source):
    script = base64.b64decode(BAKE_SCRIPT_BASE64, validate=True)
    if sha(script) != BAKE_SCRIPT_SHA:
        raise Hold("LOCAL_BAKER_SCRIPT_HASH_MISMATCH")
    root = HOME / "GPOS" / "Micrathene" / "LilBaker" / "Runs"
    root.mkdir(parents=True, exist_ok=True)
    target = root / ("S02-" + secrets.token_hex(8))
    target.mkdir(mode=0o700)
    source_copy = target / "Micrathene_S02"
    shutil.copytree(source / PREFIX.rstrip("/"), source_copy)
    script_file = target / "BAKE_MICRATHENE_ON_PHONE.sh"
    script_file.write_bytes(script)
    script_file.chmod(0o700)
    report("OWNER_INVOKED_NATIVE_BUILD_START; NO_INSTALL")
    with (target / "BUILD_LOG.txt").open("w", encoding="utf-8") as logfile:
        try:
            proc = subprocess.run(["bash", str(script_file)], cwd=str(target),
                                  stdout=logfile, stderr=subprocess.STDOUT,
                                  stdin=subprocess.DEVNULL, timeout=900, check=False)
        except subprocess.TimeoutExpired:
            raise Hold("LOCAL_BUILD_TIMEOUT; log=" + str(logfile.name))
    lines = (target / "BUILD_LOG.txt").read_text(encoding="utf-8", errors="replace").splitlines()
    for line in lines[-14:]:
        report("BUILD: " + line[:240])
    if proc.returncode:
        raise Hold("LOCAL_BUILD_FAILED; exit=" + str(proc.returncode) + "; log=" + str(target / "BUILD_LOG.txt"))
    apks = list(target.rglob("Micrathene-Local-S02-R01-DEBUG.apk"))
    if len(apks) != 1 or not apks[0].is_file():
        raise Hold("NO_EXACT_DEBUG_APK_AFTER_BUILD")
    apk = apks[0]
    digest = sha(apk.read_bytes())
    # Independent package-identity witness; source manifest alone is insufficient.
    import shutil as _shutil
    inspector = _shutil.which("aapt") or _shutil.which("aapt2")
    if inspector is None:
        raise Hold("APK_PACKAGE_INSPECTOR_MISSING")
    check = subprocess.run([inspector, "dump", "badging", str(apk)],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           text=True, errors="replace", timeout=45, check=False)
    if check.returncode or "package: name='" + PACKAGE_ID + "'" not in check.stdout:
        raise Hold("APK_BINARY_PACKAGE_IDENTITY_NOT_CONFIRMED")
    (target / "SOURCE_AND_APK_RECEIPT.json").write_text(json.dumps({
        "project": "micrathene", "source_sha256": PACKAGE_SHA,
        "package_id_declared": PACKAGE_ID, "apk_sha256": digest,
        "apk": str(apk), "installed": False,
        "debug_signer_only": True, "source_files": len(EXPECTED),
    }, indent=2), encoding="utf-8")
    report("APK_SHA256=" + digest)
    report("APK_READY=" + str(apk))
    report("APK_NOT_INSTALLED; OWNER_GATE_HOLD")


def main():
    key_file = HOME / "GPOS" / "Hands" / "s8.key"
    if not key_file.is_file() or key_file.is_symlink():
        raise Hold("EXISTING_S8_HANDS_KEY_NOT_FOUND")
    key = key_file.read_text(encoding="ascii").strip()
    if len(key) != 44:
        raise Hold("EXISTING_S8_HANDS_KEY_INVALID")
    report("AUTHENTICATED_INGREDIENT_REQUEST")
    payload = source_get(key)
    report("INGREDIENT_ARCHIVE_SHA256=" + sha(payload))
    frozen = stage(payload)
    build(frozen)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (Hold, OSError, zipfile.BadZipFile, ValueError, urllib.error.HTTPError,
            urllib.error.URLError) as error:
        report("HOLD=" + str(error))
        sys.exit(69)
