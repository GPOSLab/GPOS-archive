# GPOS Key Generator LAB04 — bounded Owner patch, October 25, 2026

This is a **derived isolated build packet**, not a new factory, app family, source lineage or deployed APK.

- Original immutable source: Git commit `d03750cb2c6ee2433bb88bd8c1c33dd1872a1ea3`, 22 protected source pins. Originals must check before applying any patches.
- **Original icon preserved** byte-for-byte. Earlier LAB04 preview/new vector must NOT replace the approved icon.
- Permanent UI stays **LAB04 DEBUG ONLY**, package `com.gpos.keymakerlab.permtrial`; original production `PERMANENT_UI_ENABLED = false` remains untouched.
- Optional separate **32-character cryptographically-random alphanumeric** signer and encrypted-backup passwords added only in disposable UI, not in RSA key generator. User must save two distinct passwords securely before submitting because the app cannot recover them.
- Existing RSA3072 / AES-GCM envelope, SAF save+reopen, second copy, signer fingerprint and key-recovery code reused, no new key format.
- Existing builder Python-path bug `ROOT/'deps/'+n` corrected to `ROOT/'deps'/n` without new compiler or runner.
- The key illustration refinement is **not assumed to be the approved launcher icon**. Existing icon preserved; an independent, narrow Art modification is still a separate design acceptance item.
- First long-term key target is Key Generator itself; signing, custody and in-place upgrade authorization remain Owner HOLD. A disposable LAB04 APK signing key is not the permanent application signer.
- Offline test method: `python3 verify_packet_offline.py && python3 test_lab04_patch.py`; alphanumeric pure-Java QA compiles `overlay/java/.../GposAlphanumericPassword.java` and `qa/GposAlphanumericPasswordTest.java` with javac, then executes the test.
- Native Android build requires the **full exact pinned source**, official SDK35, AAPT2, D8, zipalign, apksigner and official AndroidX; this container does not provide that chain. Do not claim an APK exists without physical native build + signed ZIP evidence.
- This source packet is not intended as a user phone ZIP delivery if the existing signed/authorized Supabase Lil Baker relay already transports source. Do not request GitHub CI or manual source zips as the first choice.
