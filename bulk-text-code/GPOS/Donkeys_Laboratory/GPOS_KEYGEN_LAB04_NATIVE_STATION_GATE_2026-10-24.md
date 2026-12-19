# GPOS — LAB04 native build-station qualification / Donkey receipt

Date: 2026-10-24. Native build verdict **HOLD (exit 69)**. No APK created.

**Last proven:** pinned GitHub source is readable and 22/22 pinned Git blobs matched in read-only GitHub inspection; existing LAB04 offline-safe v02 packet verified `PACKET_SHA256_PASS 29 files`; cryptographic core previously passed 17/17 JVM real-disk disposable tests.

**This test:** read-only local native toolchain inspection on the active isolated host. No Android compiler was launched because prerequisites are absent.

| Requirement | Observed |
|---|---|
| `java` | `/usr/bin/java` |
| `javac` | `/usr/bin/javac` |
| `keytool` | `/usr/bin/keytool` |
| `aapt2` | `MISSING` |
| `d8` | `MISSING` |
| `zipalign` | `MISSING` |
| `apksigner` | `MISSING` |
| Official SDK35 `android.jar` | `MISSING` |
| AndroidX documentfile-1.0.1.aar | `MISSING` |
| Complete local pinned KeyGen Android checkout | `MISSING` (GitHub originals available; no local checkout) |

**Hard safety:** No library/package/tool installation; no CI billing; no remote computer; no phone access; no production signer, no key secrets, no APK installation or release. Protected Owner HOLD unchanged.

**Exact next actual build gate:** The Owner-approved existing LAB04 v02 single-run launcher can build on a *previously qualified* machine that already has a full pinned checkout, official SDK35 android.jar, aapt2, d8, zipalign, apksigner, Java/Javac/keytool and official AndroidX documentfile AAR. It will reject missing prerequisites and make a separate `.permtrial` disposable APK, not install it. Before any computer/phone connection, tool installation, GitHub Actions consumption, release/signing or physical-phone action, preserve the separate Owner gates.

**Do not run another crypto test. Do not repeat the already accepted Galaxy S8 temporary BETA 13/13.** The smallest remaining proof is *one native LAB04 APK compile in an authorized equipped environment*, then genuine Android9 SAF save/reopen/second-backup verification.

**GPOS verdict:** 🟡 SOURCE + crypto evidence preserved / 🟠 native build station absent / 🟣 release, live permanent signer and device modification Owner HOLD.

**Maya/Kirill/Jerry:** When a native candidate exists, apply the pre-build scenario (partial touch failure, retry storms, recovery after orientation change); test only affected risk on the real candidate.

**Marusya:** Bounded receipt, not a new canonical KeyGen release or changed baseline.

**BONE WATCH:** Candidate recurring failure mode = compiler absent at chosen build road, preflight should fail fast before consuming CI/Owner time; already aligned with existing Donkey Test #1 infra gate; dedupe, no new XP/Bone.
