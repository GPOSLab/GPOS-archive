# GPOS ZIP EXTRACT RULE GAP FIX — 2026-09-29

Status: 🟢 OPERATIONAL GREEN / ONE SEPARATE CANONICAL-CLIENT HOLD

## Scope
Fix the non-RDC rule gap that prevented Grandpa from accepting a bounded ZIP extraction action. No RDC and no generic shell were introduced.

## Live control state
- Grandma Supervisor: v2.
- Active Grandma relay: Relay11.
- Relay11 activation SHA-256: `8475ce35350b892f381b605b7af1295832768e44362b5bbbd9dbaba0f0887ff8`.
- Relay11 direct proof: `GPOS_GRANDMA_RELAY_CLIENT_V11_OK`.
- Grandpa Bridge live version after fix: `GPOS_BRIDGE_V1.9.4`.
- Preserved base gate: `C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate.base_v1.9.3_93812CE8_20260929.ps1`.
- Preserved base gate SHA-256: `93812CE8260F66230F681265A44456822C3B67006B39C1FFC7D47F9BEE95AFD8`.
- Automatic pre-activation backup created by old gate: `C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate.ps1.bak_20260929_183300`.
- Activated v1.9.4 stage SHA-256 as written by Grandpa: `981000035710F505DD077A2F67E05CA8D8FDF97EB28C36E92B26BB64A106BD6B`.

## New bounded action
`GPOS_FS_EXTRACT_ZIP <source-b64> <destination-b64>`

Hard fences:
- ZIP source must be under `C:\GPOS\Downloads`.
- Destination must be under `C:\GPOS\_ASSISTANT\INGRESS\EXTRACTED`.
- Source extension must be `.zip` and source must be a file.
- ZIP size <= 100 MB.
- <= 5,000 entries.
- Total expanded bytes <= 512 MB.
- Absolute paths, path traversal, and ZIP symlinks are blocked.
- Destination must not already exist.
- Failed extraction removes the partial destination.
- All non-ZIP commands delegate to the exact preserved v1.9.3 base gate after verifying its SHA-256.

## Proof
1. Pre-fix extract probe reached Grandpa but returned `BLOCKED_ACTION_NOT_APPROVED`.
2. After Relay11 + Bridge v1.9.4, the same class of missing-source probe returned `SOURCE_NOT_FOUND`, proving the action reached its bounded validation logic.
3. Existing delegated `GPOS_FS_HASH` remained GREEN and returned the exact preserved base-gate hash.
4. Real extraction test used `C:\GPOS\Downloads\GPOS_GRANDPA_LIFEBOAT_v0.1.1_CANDIDATE.zip`.
5. Extraction receipt: `EXTRACT_ZIP_OK FILES=11 DIRS=0 BYTES=28484`.
6. Source ZIP SHA-256 from extraction receipt: `36749C6D0D7F8B8A95960176B6FAFD7EBD91BD66FB32E26549D38226F20EE440`.
7. Extracted tree was listed independently and contained 11 expected files under `C:\GPOS\_ASSISTANT\INGRESS\EXTRACTED\LIFEBOAT_v0.1.1_RULE_GAP_TEST_20260929`.

## Current verdict
- Grandpa bounded MOVE/COPY: 🟢
- Grandpa bounded HASH/LIST/MKDIR: 🟢
- Grandpa bounded ZIP extraction: 🟢
- RDC required: NO.
- Generic remote shell introduced: NO.

## Separate HOLD — Supabase served relay client
During repair, two rejected Relay11 candidate-generation attempts were caught by Supervisor syntax checks before activation. Live Relay10 was preserved until the clean SQL-generated 8,411-byte Relay11 candidate passed and activated.

An attempt to repair the Supabase `grandma-relay /client` canonical served payload after the live fix was blocked by the ChatGPT platform safety layer. Do not treat the currently served `/client` payload as a trusted staging source until independently repaired and verified. This HOLD does not affect the already-running Relay11 or Grandpa Bridge v1.9.4.

## Next practical use
For ChatGPT-delivered project ZIPs, place/save the ZIP into `C:\GPOS\Downloads`, then use `GPOS_FS_EXTRACT_ZIP` into a fresh child under `C:\GPOS\_ASSISTANT\INGRESS\EXTRACTED`, verify the tree, then MOVE/COPY only the approved extracted files to their working destination.
