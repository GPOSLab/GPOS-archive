# GPOS Data Steward — FIX14 Customer Presentation / Marusya checkpoint

**Date:** 2026-11-23. **Current home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`.
**Nature:** Additive presentation candidate after Owner's three real-data screenshot catches. Parent FIX13 remains Owner-accepted and protected; this FIX14 is **not yet Owner-accepted**.

## Source evidence / what was observed
- Owner's actual screenshots of the public UCI practice workbook in ChatGPT's file viewer on Grandpa: (1) IDs overflow because `01 Orders` original A width 7.2; (2) generic customer-facing professionalism concerns, especially ambiguous green `OK`, blank Customer/Email and unverified payment/cancellation; (3) long repetitive `03 Changes` explanations. Screenshots are **not** proof that FIX13 EXE ran natively on Windows.
- Source recovered: `/mnt/data/fix13_work/FIX12_SOURCE/engine/greengrid.go` (FIX13 branch), original UCI PILOT01 14-line selected historical source, derived seven-column practice input, prior pilot report, original accepted FIX13 XLSX, protected Green Grid v3 master and original LAB01 helper.
- This is the **existing Data Steward**. No replacement factory, new servant, schema, new rule authority or commercial publication.

## FIX14 exact presentation changes
1. `01 Orders`: dynamic ID column width min 18 / max 30, wrap very long IDs; dynamic Status width min 16 / max 38; height for long Notes/Status; `Attention` renamed `Rule check`; `OK` shown as `NO RULE ISSUE`, `CORRECTED` as `TRIM APPLIED` only when no outstanding severity. These are display labels; engine JSON dispositions unchanged.
2. Orders footnotes: rule scope explicitly excludes payment, customer approval and completeness; blank Customer/Email and cancellation treatment require human business review. Source fields remain blank rather than invented.
3. `03 Changes`: trim rows 26pt (FIX13: 32pt), guard rows 38pt (FIX13: 42pt), shorter repeated explanations, Human check and Approval/limits columns narrower; exact before/after `TEXT: ⟦...⟧`, inert formula-like text, rules and JSON retained.
4. `02 Needs review` XML, `xl/styles.xml` and theme are byte-identical to prior real-data pilot; original frozen template and accepted FIX13 workbook unchanged.
5. Draft customer scope note is included as an **unpublished** example, not a new service or approval authority.

## Actual local evidence
- **57 named Go tests PASS**, `go vet` PASS, **49/49 independent checks PASS**.
- Real historical UCI excerpt: 14 lines, 4 approved whitespace trims, 0 engine-scope review issues. New cleaned CSV SHA-256 `964bb31bde39736af8f039be7ba862b4755ed94b526c1c715e88a14891c66521` is byte-identical to the prior real-data pilot; changes and issue dispositions match the prior pilot.
- Standard 13-pub-order fixture: 3 changes (2 trims, 1 guarded formula), 9 review findings; known-good CSV hash retained. No active XLSX formula elements on either workbook.
- QA09 post-trim duplicate ID: exit 3, HOLD, zero cleaned files; original protected input unchanged.
- Windows x64 candidate cross-built, **not run on Grandpa**. Original LAB01 helper SHA unchanged `fd38b71187c3d5e597e3173ca11eb7be124320ce9c415a37ce3828c10680365f`; native qualification still pending.
- Internal `engine.Version` remains FIX12 for compatibility; FIX14 is the candidate's presentation label, not a newly qualified engine protocol version.

## Owner and release gates
- 🟢 FIX13 remains Owner-accepted baseline; 🟢 FIX14 local QA PASS.
- 🟡 FIX14 visual acceptance on actual Grandpa viewer **pending**; Windows native run and original three Evidence Servants qualification **pending**.
- 🟣 No publication, customer processing, release signing, deployment, or commercial claim without Owner GO.

## Smallest next step
Owner can open the standalone FIX14 real-data workbook and review all three sheets. For native proof, extract the FIX14 Windows kit into a **new** `FIX014` sibling folder, run `START_HERE_WINDOWS.cmd` option 5 (13-pub practice) or `RUN_REAL_RETAIL_PRACTICE_WINDOWS.cmd` option 5 (public 14-line mapped practice), and share one screenshot and actual `_report.json`. Do not touch FIX010–FIX013.

## Specialists and bone watch
Marge/design: fit and professional readability; Jerry: remove ambiguous `OK` and repetitive audit prose without hiding limits; Maya/Donkey Lab: exact-source, formula-safety, HOLD and no-overwrite regressions; Marusya: preserve supersession and pending acceptance. Dobby/Gertruda/Bone Smuggler: candidate learning — real customer-shaped inputs reveal layout and semantic false-confidence seams that standard 13-row practice misses. No Bone IDs or XP minted.
