# GPOS / Disposable Teen — Mission Control RGY Cartridge LAB01
**Date:** 2026-11-02 Toronto | **Current status:** 🟢 isolated native Go test profile built and tested; 🟠 live connected GPOS routing NOT PROVEN; 🟣 persistent host/remote deployment/Owner protected systems HOLD.

## My English
Kirill's vending machine now has an **isolated Mission Control cartridge**. It checks the proposed handoff chain—commands, specialists, actual-tool evidence, qualified Fairies, QA and Marusya—and refuses to trust an advertised GREEN unless source files, work-order, exact handoff hashes and recorded results agree.

**RECHECK** reads the evidence a second time. A deliberately modified sample that originally reported GREEN is classified **RED / FALSE_GREEN**. This is a real tested **validator**. It does **NOT** prove GPOS globally auto-calls characters or Fairies.

## User-visible controls
- **Sensor:** three RGY lamps (`sensor=GREEN|YELLOW|RED`) represent the evidence verdict, but the underlying GPOS `verdict` also preserves **ORANGE** (broken connection) and **PURPLE** (Owner HOLD). Neither is silently relabeled GREEN.
- **Claim check:** `claimed_colour` is an input claim, never a source of truth. `colour_alert` identifies `FALSE_GREEN`, `FALSE_YELLOW`, or `FALSE_RED` when the measured classification differs.
- **Quick recheck:** `quick_recheck(bundle,root,prior)` re-reads actual work-order and stage files, recomputes hashes, verifies chain and source snapshot, compares previous vs current verdict, and reports `changed`. A changed bundle or artifact refuses the old stamp.
- **No hidden actions:** validator only reads explicitly named relative files under a chosen folder; rejects URL/command fields, path traversal, symlinks and malformed SHA pins. It never runs a Fairy or installs an app.

## Connection map assessed by this cartridge
`OWNER WORK ORDER → Source admission (Ray/Gertruda) → command routing (TOOL006) → characters (Jenny/Marge) → Source Fairy → producer (Gecko/Chameleon/UI Forge) → Evidence Fairy → Donkey/Farnsworth QA → Archive Fairy → Delivery Fairy → Marusya return`.

Each stage must carry its `actor`, `effect`, `state`, `artifact`, `sha256`, `observed_utc` and `input_sha256` pinned to the **previous stage's output hash**. Required command names include RIGHT MEMORY, AUSWEISE, CELLAR BEFORE BUILD, MISSION CONTROL, SHOW ME THE RECEIPT and MARUSYA CHECKPOINT. This is an expected test contract; stages inside demo data are **synthetic labels, not real workers**.

## 🟢 What was ACTUALLY executed here
- Recovered existing November 1 SHARK3 additive Go bench source from `/GPOS/Donkeys_Laboratory/GPOS_Disposable_Teen_SHARK3_Additive_Candidate_2026-11-01.zip` (read from Library, original left unchanged).
- Modified only an isolated copy of `teenbench/main.go` to add **one** fixed profile `gpos-mission-control-rgy-lab01-unittest` and new source-pin file `missionpins.go`. Existing `pins.go`, `sharkpins.go` and `go.mod` remained byte-identical to the recovered source.
- Go build and `go vet ./...` succeeded on local Linux.
- **32/32** genuine Python unit tests passed via a real source-hash-pinned Go native loopback test job (new synthetic workflow fixtures, many deliberately bad cases).
- **9/9** local Go bench admission, real subprocess, duplicate admission, immutable receipt and log-readback checks PASS. See `LOCAL_ACCEPTANCE_RECEIPT.json` and newest `evidence/teen_*.json` plus `.log`.
- One **tampered pinned source** was refused by the same Go bench with `HOLD/SOURCE_HASH_MISMATCH`, using a disposable test copy only.
- Existing SHARK3 static auditor profile still ran its **8/8** synthetic tests through the updated Go bench in one bounded regression.
- Demo evidence: clean lab fixture GREEN → unchanged quick recheck GREEN → modified producer output RED / `FALSE_GREEN`.

## 🟠 What remains OPEN
1. This recovered November 1 source archive lacks all **four pinned original LAB02 fixture bytes**. The original 12/12 suite was historically qualified but **NOT rerun against this changed Go candidate**. No overall promotion.
2. Remote installed ChatGPT Disposable Teen plugin has two read-only status/receipt tools and **no authorized live `run_test` / persistent native execution host** at last check. Our test was `CHAT_ORCHESTRATED_LOCAL_GO_BENCH`, not remote plugin dispatch.
3. Test fixtures are entirely synthetic. Real characters were not autonomous actors; no Gecko/Chameleon/UI Forge or Fairy worker was invoked in this new job. Native `LOCAL_UNATTESTED` evidence remains YELLOW until a separately verified trusted worker/attestation route exists.
4. SHA-256 integrity alone proves byte equality to supplied pins, **not** a trusted identity or independent human approval when an attacker can replace both pin and evidence. Future live qualification needs authenticated source custody, independent receipts and real natural-use first-pass routing tests.
5. No Windows EXE or Android APK was created/installed; Go compiled only for temporary Linux lab execution. Protected originals, Grandpa, Grandma, GitHub, Supabase and live GPOS systems were not modified.

## TRY THE RGY SENSOR — DEMO ONLY
On Windows 10 with Python 3 installed, extract this source pack to a folder and run `DEMO_QUICK_RECHECK_WINDOWS.cmd`. It uses packaged **fake** evidence and shows an unchanged recheck followed by a deliberately tampered recheck. It does not connect to a phone, PC, Fairy or the installed Teen plugin.

Or run with Python:

```bash
python3 fixtures/GPOS_Teen_Mission_Control_RGY_LAB01/mission_control_rgy.py \
  --bundle demo/clean/demo_bundle.json --root demo/clean \
  --prior demo/clean/SNAPSHOT_INITIAL.json

python3 fixtures/GPOS_Teen_Mission_Control_RGY_LAB01/mission_control_rgy.py \
  --bundle demo/changed_after_snapshot/demo_bundle.json \
  --root demo/changed_after_snapshot \
  --prior demo/clean/SNAPSHOT_INITIAL.json
```

Expected verdicts: `GREEN` **fixture-only** and then `RED` with `FALSE_GREEN`. A genuine GPOS job cannot be declared GREEN by reusing these synthetic fixtures.

## Specific future integration gate
Use the existing Teen bench/work card. Recover original LAB02 fixtures and rerun its regression. Have the existing ART PIPE produce a single *real* bounded material artifact with actual worker receipts, qualified source/attestations and Owner authority. Feed the existing cartridge a **trusted** evidence bundle, observe rejected missing/fake handoffs, independently check the result, and only then consider persistent remote host dispatch. No new dispatcher or parallel testing system.

### GPOS / DM opinions
**GPOS — 🟢 for isolated cartridge source/logic and local Go execution; 🟠 for live connection; 🟣 for deployment.**

**DM — 🟢 agree on the cartridge contract; 🟡 require independent authenticated evidence, old-profile regression and natural-use integration before calling the factory connected.**

### Marusya
**KEEP:** original existing Teen source and status-only plugin. **NEW:** isolated RGY candidate and logs, hashes. **HOLD:** remote native connection and any protected-system changes. **NEXT:** trusted, real Art Pipe event receipt input to this exact profile. This file is a deliverable in the current chat; it has **not** been filed into permanent GPOS Library or installed anywhere.

### 🦴 BONE WATCH / MINING FINDINGS
Candidate: traffic-light assertions need a second evidence read with source/content hashes **and chained input/output pins**, and GREEN needs an explicit evidence scope. No Bone ID or XP awarded.
