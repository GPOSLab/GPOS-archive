# GPOS KeyGen Lil Baker LAB04 — Native Builder Repair01

Date: 2026-10-24 (Toronto). Scope: same isolated KeyGen LAB04 source, original SDK/build road. No original application source edits, phone install, real Owner keys, production signing, GitHub Actions, repository writes or release.

## Screenshot-based field evidence
Galaxy S8 / Termux real run reached `SOURCE_ORIGINAL_FILES_VERIFIED=22`, received BouncyCastle 1.80 dependency jars, received official Android 35 platform, and used existing Media Player zipalign compatibility route. Builder launched and produced PACEMAKER but then failed before compilation with `TypeError: unsupported operand type(s) for +: 'PosixPath' and 'str'` at `build_keygen_lab04.py:282`, `ROOT/'deps/'+n`. The earlier ZIP missing error was an unrelated old road; the launcher passed its corrected SHA256 gate.

## Actual repair
- Exact recipe builder source original SHA256: `89640defb24ae133b527111f216d33eff8bf3cc5e09ab08d1072b742451b9127`.
- One-line source patch: `ROOT/'deps/'+n` to `ROOT/'deps'/n`. New SHA256: `a673041e70ee05123b3dd8e78d6bd7b92929f73ca89299ab68bcbaae98fa74b4`.
- Local targeted tests: Python AST compile PASS, exactly one changed line PASS, five migration/readiness cases PASS (old -> new, identical repeat, tamper refuse, unrelated file refuse, symlink refuse). All six recipe SHA256 entries self-consistent in local repair candidate. No native Android compile was performed in the ChatGPT environment.
- Existing live Supabase `gpos-s8-keygen-lilbaker-v1` updated from v3 to v4 by surgical recipe+client change, preserving server `allowed(req)` device-key authentication and other cloud functions. Readback verified v4 ACTIVE, original private pinned commit unchanged, four source part functions ACTIVE v1, all source version/protected gates intact.
- New exact client served from v4 encoded source is **10,826 bytes**, SHA256 `15b42182e14cd8cfb533e6da5fdb3158ea5bc140643720d56ec0bb976b1988a5`. (Derived by reproducing the precise deployed-source patch on the previous byte-matched v3 launcher; management API readback confirmed the new length and anchor changes. A physical HTTP endpoint checksum is pending phone execution.)
- New client permits replacing only `build_keygen_lab04.py` when its **existing** hash matches the exact old recipe and the **new** expected hash matches the patched file; no generalized overwrite permission. Other originals remain immutable.

## Verdicts
GPOS: 🟢 22/22 sources arrived on actual phone, native-builder path typo corrected/readback, 🟡 one real LAB04 compile still pending, 🟣 owner signing/install/release HOLD.
DM: agrees; one next phone command, no repeated crypto proof or broad factory loops. Jerry: prevent false claim that downloading SDK means native APK built. Marusya: v4 supersedes live Lil Baker v3 client; original KeyGen source and frozen Owner hold unchanged.

## Next proof
Run the v4 SHA-gated one-command Termux builder on Galaxy S8. Record either `LIL_BAKER: APK_READY=` and `APK_SHA256=` or exact single `HOLD=` / `BUILD_BLOCKER=`. Do not install debug candidate pending acceptance.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate recurring class: Python pathlib `/` composition confused with string concatenation; preflight statically analyze builder before field handoff. Existing principle: byte-pinned safe one-file migration with an explicit original→replacement hash pair. No Bone ID/XP promoted.
