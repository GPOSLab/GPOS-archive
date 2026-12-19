# GPOS CDU Mini P10 — QA and Simpsons Jury / 3 November 2026

## Scope and method
Owner requested all relevant QA plus Simpsons jury. Review lenses below were applied analytically by the assistant against **actual source and Chromium playback/window tests**, not by autonomous cartoon specialists or real human inspectors. Original 13 lens system remains protected; Simpsons character casting is a mnemonic mapping, not a replacement authority. Seat 1 Fat Tony supersedes Burns according to the later 30 October reconciliation.

## Test receipt
- Live Chromium interactions: **33/33 PASS**, test source `qa_p10.py` and result JSON.
- Original/provenance checks: **10/10 PASS**, `source_gate.py` and result JSON.
- Verified separate playlist/EQ windows: browser popup windows opened through user clicks; actual window outerHeight changed 260 to 115 during SHADE, then restored. X closes; main LIST/EQ reopens.
- Real local audio: generated WAV imported; selecting from separate playlist updated the main player. Queue retained after popup closed.
- Popup blocker: deliberately blocked `window.open`; attached fallback visibly reported instead of failing silently.
- Browser origin: Chromium admin policy blocked direct file:// and loopback navigation; tests used `page.set_content` and cannot establish Grandpa local-file popup behavior.
- Field native Windows 10: **NOT TESTED**. Signed EXE/public deployment: **NOT DONE**.

## Simpsons jury — 13 distinct lenses
| Seat | Lens | Test/application | Result |
| --- | --- | --- | --- |
| 1 Fat Tony | Cost/waste | One-file core, no new library/deployment costs; reused P09 | GREEN within source |
| 2 Cletus | No instructions | One-click LIST/EQ, SHADE/restore/close with main buttons | GREEN browser |
| 3 Grandpa Simpson | Legacy/readability | compact 580px shell, thin text; actual Grandpa Windows still unknown | YELLOW field |
| 4 Comic Book Guy | Obvious ugliness | Actual main, playlist and EQ screenshots inspected; premium finish subjective | YELLOW Owner taste |
| 5 Professor Frink | Fragility | Cross-window EQ change reaches original filter; no page errors | GREEN browser |
| 6 Chief Wiggum | Obvious security | No fetch/XHR/WebSocket/eval in source; local file chooser only | GREEN bounded source, not pen test |
| 7 Krusty | Overpromising | Package labelled TEST, not a signed native commercial application | GREEN truthfulness |
| 8 Bullies | Misuse/sabotage | Browser popups deliberately blocked: attached fallback works | GREEN browser |
| 9 Principal Skinner | Requirements | Warm P09 colour/typography, mini size, no mobile, real modules | GREEN source |
| 10 Edna Krabappel | Consistency | EQ ten slim controls, separate playlist rows, no waveform | GREEN UI checks, YELLOW owner taste |
| 11 Kent Brockman | Evidence | Test counts, actual PNGs, source hashes and explicit limits | GREEN receipt |
| 12 Groundskeeper Willie | Regression | P09 audio graph matched excluding declared analyzer cosmetics; original assets preserved | GREEN source |
| 13 Ralph Wiggum | Confusion/danger | Visible button names, popup-blocked explanation, main reopen path | GREEN browser |

## Specialist support (distinct from jury)
Marge/Jenny: original approved compact shape/colour frozen; Kolobok: measured widths and slider/key geometry; Dr. Hibbert: change localized to presentation and module controls; Moe + Michelin Guest: inspected actual PNG finish, not independent human product signoff; Jerry: ensured 'SHADE' vs native OS minimization is explained; Mayya/Donkey/Farnsworth: actual regression and source proof; Spike: **COMMERCIAL/FINAL RELEASE HOLD**, because Owner visual and Grandpa Windows field acceptance remain unresolved; Marusya: checkpoint and protected original hash; Dobby/Gertruda/Bone Smuggler: source/provenance and reusable finding.

## Final verdict
GPOS: GREEN — isolated Chromium functionality (33+10 checks). YELLOW — actual Grandpa application behavior and visual acceptance. PURPLE — sale, signed native installer and public release.
DM: The new arrangement is more faithful to classic Winamp convenience than an attached dashboard. It is still a browser-app candidate, not a full native module manager.

## Bone watch
Candidate: module SHADE/restore/close must preserve the queue/EQ and be tested with blocked popups, not just visually shown. No Bone/XP awarded.
