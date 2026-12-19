# CHA ORGAN 002 — REPLACEABLE ARTIST ADAPTER / ROUTER — 2026-09-28

**Status:** 🟡 HIGH-VALUE ARCHITECTURAL CANDIDATE / PARTIALLY FINGERPRINTED / NOT LAB-PROVEN  
**Institution:** GPOS Salvage School → Reanimator Track  
**Source body:** `C:\GPOS\Projects\STANDALONE\Crooked Hand Artist`  
**Authority:** Evidence/continuity card only. No Gear Shop promotion and no destructive authorization.

## 1. ORGAN BOUNDARY

**job request → router/capability decision → replaceable artist adapter → normalized candidate result → downstream quality/verification**

The reusable organ is the stable socket between CHA workflow and interchangeable image engines, not any particular model or cloud provider.

## 2. EVIDENCE-BACKED COMPONENTS

Fingerprint-confirmed members:
- `CHA_ArtistBackend001.py` — SHA-256 `2A55165A44E6FDC1FC7930B1F5939B84B8E212FC2A033DA5A14811A100FE8B9D`
- `CHA_CreateRouterP3_003.py` — SHA-256 `DCC15006958646C0845D6DA32F9EAAEF3BECC4F819E65728E0E35B4F5D22C67A`
- `CHA_LaMaArtist001.py` — SHA-256 `89A7A503B6712E853FD2E8609BC34572C41431E6E25DD93E5DDFB150E4D7CB2E`

Listing-proven related files:
- `CHA_CreateArtist001.py`
- `CHA_CreateLane001.py`
- `CHA_EditLane001.py`
- `CHA_CreateRouterP3_001.py`
- `CHA_CreateRouterP3_002.py`
- Cloudflare artist/preflight helpers
- OpenAI artist adapter
- Klein transport/asset helpers

Pending exact fingerprints were requested for `CHA_CreateArtist001.py` and `CHA_CreateLane001.py`, but the Grandpa SSH road dropped before receipts completed.

## 3. BEHAVIORAL / ARCHITECTURAL EVIDENCE

Project records explicitly state that a **replaceable backend architecture** had been demonstrated and that cloud/local artists could be swapped without rebuilding CHA.

Phase-2 evidence also proves multiple candidate engines were benchmarked against the same frozen prompts:
- OpenVINO Stable Diffusion 1.5 INT8 CPU — worked but was too slow for interactive core.
- OpenVINO LCM DreamShaper v7 INT8 CPU — generated all three frozen prompts faster and was the best local no-credit candidate at that checkpoint.
- Intel UHD 620 GPU path was slower than CPU for the same candidate.

This is useful evidence that CHA already treated artists as replaceable employees rather than project identity.

## 4. NDT CRACK MAP

Source-level interface inspection remains open. Prove before transplant:
- exact adapter method/signature contract;
- sync vs async assumptions;
- prompt/image/mask input normalization;
- output path vs in-memory image contract;
- error/timeout/retry semantics;
- capability discovery (create/edit/remove/design, size/aspect, text handling);
- how router chooses an artist and how fallback is represented;
- whether routing depends on globals, file-system layout or provider-specific fields;
- whether provider credentials can leak across adapters;
- whether candidate metadata/provenance is preserved consistently;
- licensing/provenance for any directly reused provider integration.

## 5. SCAMMER CHALLENGE

😈 Multiple artist files do **not** automatically prove a clean common interface.

Possible false treasure:
- several adapters may simply be one-off scripts with similar names;
- router logic may encode historical experiments rather than durable policy;
- cloud adapters may contain credential-specific or obsolete API assumptions;
- a model that once worked locally is not evidence it belongs in future CHA.

Therefore salvage the **socket/contract idea first**, not the provider implementations by default.

## 6. BONE SMUGGLER CLASSIFICATION

😏 **KEEP / PROVE**
- artist interface boundary;
- job/router separation;
- normalized candidate result concept;
- capability-based routing/fallback if source inspection proves it clean.

🟡 **HISTORICAL / OPTIONAL EMPLOYEES**
- LaMa adapter;
- OpenVINO local artists;
- Cloudflare/OpenAI/Klein experiments.

No artist backend is CHA identity.

## 7. REANIMATOR LAB PROOF PLAN

After backup GREEN and a qualified source/extraction path:
1. Reimplement the smallest backend interface in quarantine.
2. Attach deterministic FakeArtist-A and FakeArtist-B with deliberately different capabilities.
3. Route CREATE and EDIT jobs without changing workflow code.
4. Prove normalized success, failure, malformed-result and timeout handling.
5. Prove one backend can be removed/replaced without touching the app shell.
6. Preserve provider name/version/provenance on every result.
7. Only then attach one real local artist.
8. Run the same frozen jobs and compare behavior.

## 8. CURRENT VERDICT

**GPOS:** 🟢 worth preserving as an architectural organ.  
**Engineering:** 🟢 a stable artist socket is more durable than any historical model choice.  
**Agreement:** full.  
**Promotion:** 🟡 candidate only until clean interface proof.
