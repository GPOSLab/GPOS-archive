# GPOS PHOTO ORGANIZER — P1 ANDROID-ONLY EXPERIENCE / DESIGN REVIEW

**Date:** 2026-10-22 (Toronto)  
**Authorization:** Owner GO for review/refinement of native-Android design and acceptance criteria only.  
**Verdict:** 🟢 Design-review deliverables produced / 🟡 Owner P1 acceptance HOLD / 🔴 No source/phone/build/release proof.  
**Original app identity:** Android-only on former Grandma (Samsung S20 FE). Exact original APK/source, first-icon bytes, package ID, signer and actual feature contract not recovered. **Never describe a Windows Photo Organizer product.**

## 1. Evidence compared before deciding

| Artifact | Fingerprint | Actually contributes | Cannot establish |
|---|---|---|---|
| Updated UI Forge v1 / Android HTML variant | SHA-256 `c31de3288d56fd5c679b42605785c3490afe6e0cd9e76a3c6f8f4ec2fa6023ca` | Simple *wife-first*, photo-first layout, 48px tap sizing in static contract, Photos/Find/Review/Organize and Compare, Advanced Details hidden | A native Android APK, tested Android usability, original-app source |
| GPOS Pro Android-style v1.2 HTML | SHA-256 `00257dd759250962fa3ada2e9be61d360e695dc98fb53b8e3811bda759b7a6e6` | Evidence/HOLD vocabulary, Pro mode, dry-run-only direction, segmented review design | Live runtime metrics, original functionality, any Android scanner |
| Prior Android lineage audit + recovery brief, October 21–22 | Prior Library evidence | Correct original Android-only history, project HOLDs, safe scan/permissions principles | Recovered original APK or accepted new build plan |
| Python/Tk repaired lab | Separate source with bounded tests | Example of candid partial-scan warnings, deterministic ranking, read-only decisions | The original Android architecture, permissions or Unix symlink messages on Android |

### Source inspection: contradictions this P1 review resolves

1. **Mode default conflict**: The friendly UI Forge variant is explicitly for a nontechnical first-time user; GPOS Pro v1.2 sets `default_mode=GPOS_PRO`. **Decision proposal:** normal-user mode opens first. GPOS Pro lives in Advanced Details; it is not a second app or a new permission level.
2. **Misleading action wording**: old mobile mockup literally uses `Keep this` and `Save this preview` even though its route contract has no destructive actions. **Decision proposal:** `Mark as preferred`, `Keep both in review`, `Review later`, `Save review choices (in app only)` with explanatory `No photos changed`.
3. **Misleading counts/progress**: old mockups hardcode sample results including `131 files`, `18 groups` and `ENGINE GREEN`. **Decision proposal:** show empty state until actual native scan completes; static design displays clearly watermarked **SAMPLE, NOT REAL PHOTOS** examples only.
4. **Ambiguous Organize**: older `Organize` tab offers a plan but no file mutations. **Decision proposal:** `Plan` or `Preview plan` with explicit `Nothing moved or deleted`. Real organization operations are not included in P1 or a first read-only build.
5. **Missing skipped reasons**: later Python GUI proved this is a worthwhile clarity problem; Android UI mockups omit `PARTIAL` with reasons. **Decision proposal:** include expandable `Why were some photos skipped?`, no raw paths on shareable receipts.
6. **Platform mismatch**: responsive contracts include expanded desktop layouts and a Windows specimen. This is **UI research only** and cannot create a Windows product, Windows feature scope or Windows acceptance gate.
7. **Historic jury OPEN**: old `jury_receipt.json` recorded 12/13 pass and one hold: a zero-explanation real first-use test by end user. That hold remains unresolved; no pretending the wife/end user tested this design today.

## 2. Recommended *candidate* mobile information architecture

```
[HOME: Your photos]
    ├── Choose a folder / photos -> [ANDROID SYSTEM PICKER]
    │                               └── Cancel -> HOME unchanged
    ├── After grant -> [SCANNING: progress / cancel]
    │                     └── [RESULT: COMPLETE / PARTIAL / FAILED / CANCELLED / UNKNOWN]
    │                           ├── See why items were skipped
    │                           └── Review photos
    ├── [FIND] -> All / Exact matches / Similar / Screenshots (actual data only)
    ├── [REVIEW] -> [COMPARE] -> Mark preferred / Keep both / Review later
    └── [PLAN PREVIEW] -> proposed grouping only; Nothing moved or deleted

[ADVANCED DETAILS: GPOS Pro] -> session scope / source integrity / warnings / evidence,
                                  never a new permission or release authority
```

### Screen by screen

| Screen | What the user sees | Primary action | Safety and empty states |
|---|---|---|---|
| **Home** | One explanation, one big choose-folder button, privacy notice | `Choose photos to review` | `We won't change any files.` Do not show sample counts as actual |
| **Android picker** | Native system-managed location chooser | Select folder | Cancel -> home, no scan. No hidden all-storage access |
| **Scanning** | Only measured count/progress (if known), clearly named selected collection | `Cancel scan` | Indeterminate progress if total unknown; never fabricate percentage |
| **Results** | One of `COMPLETE/PARTIAL/FAILED/CANCELLED/UNKNOWN`, exact counts, privacy-safe reasons | `Review matches` / `See skipped items` | PARTIAL and errors remain explicit; zero photos is not automatically scan failure |
| **Find** | Photo tiles with sensible filters; exact and similar separated | `Review exact matches` | If no results, state what was actually scanned, not that the phone has none |
| **Compare** | Two or more actual photos with badges and accessible comparisons | `Mark preferred` / `Keep both` / `Review later` | Changes review decisions ONLY; no physical photo writes |
| **Plan preview** | Prospective organization list and clearly marked HOLDs | `Save review choices (in app only)` | `Nothing moved, renamed or deleted`; no action to run a plan |
| **Advanced details / GPOS Pro** | Read-only evidence, input scope, skip errors, verifiable result receipt | `View scan details` | Only expand on demand; redacted shareable output, no false GREEN |

### Copy examples (UI proposal)

- Before first scan: **Choose photos to review** — *We'll look for possible duplicates. Your files won't change.*
- Complete: **Scan complete** — *Reviewed 24 accessible photos. No files changed.* (24 is an illustrative copy example, not recorded data.)
- Partial: **Some photos couldn't be checked** — *18 inspected; 3 skipped. See why.* (illustrative only.)
- Uncertain resemblance: **These look similar** — *Please choose what you'd like to review later.*
- Compare: **Mark preferred** — *This marks your choice in the app only.*
- Plan: **Preview only** — *Nothing will be moved or deleted.*
- Permission denied: **We couldn't open that collection** — *Choose another folder or check permission. Your photos are unchanged.*

## 3. Android technology assumptions — research, not implemented

- **Primary candidate:** SAF `ACTION_OPEN_DOCUMENT_TREE` for explicit user-chosen directory; available since Android 5.0/API21. Scoped to the chosen provider tree, and later Android versions may restrict choosing roots/Download. Android documentation: https://developer.android.com/training/data-storage/shared/documents-files.
- A **MediaStore/gallery-wide** path is a distinct UX/permission proposal; on Android 9/API28 gallery-wide reads may require `READ_EXTERNAL_STORAGE`, and should not be silently treated as equivalent to the SAF tree grant. Android documentation: https://developer.android.com/training/data-storage.
- App package ID, signer, actual Android target/min API and framework choice are **not defined** by this P1 proposal. Existing Galaxy S8 Android9 could be an authorized future QA target, not the old Grandma's original requirement.
- Do not claim Unix symlink mechanics apply directly to Android content URIs. Actual Android URI/provider containment and permissions require their own native checks.

## 4. Acceptance and negative proof

Companion `P1_ANDROID_ACCEPTANCE_MATRIX.json` defines **24 explicit candidate criteria** with independent acceptance ideas, e.g., permission deny/cancel/revoke, partial scan, unknown/failed session, duplicate grouping, sensitivity of image content, deterministic review ordering, private reports, accessible mobile UI, and feature absence of any write/delete path.

**Status:** These are proposed future tests, **not executed Android tests**. The design file can be statically checked against exact archived UI strings and artifacts. No usability PASS can be claimed until a real independent end user tries it without an explanation. No device field proof until an approved Android runtime test.

## 5. Production / character review, with observable effects

- **Marge (creative director):** resolved UX priority in favour of simple home, understandable comparisons and warning transparency, not a command console default.
- **Jenny (brief engineer):** split user-facing copy, native system picker, source/status evidence and negative acceptance criteria into an implementable candidate contract; did not implement source.
- **Jerry (mouse-hole):** located exact contradictory source strings (`Keep this`, `Save this preview`, static counts) and flagged false-action/false-progress risk.
- **Kirill lens:** zero-explanation first-use check remains OPEN; a simulated first-use critique is not real human QA.
- **Ned (friction):** identified system-permission failure, extra mode switch and opaque tech language as specific burden; default uses one action.
- **Tom (boundary):** read-only and least-privilege candidate; destructive paths locked out pending separate authority.
- **Chef (anti-bloat):** one Android product, reuse prior UI Forge source, no Windows line and no new product or production chain.
- **Farnsworth:** historical 12/13 jury static proof is not real-user acceptance, and archived prototype metrics are not live data. Future tests need real engine + negative proof.
- **Gertruda / Dobby:** pinned exact hash and member identity of recovered source packages; original Android APK not conflated with mockups.
- **Marusya:** P1 note and acceptance checklist local working deliverables; canonical product records, platform lineage, KeyGen, and all release gates unchanged.

## 6. GPOS and DM opinion / explicit handoff

**GPOS opinion:** 🟢 Approve this as the preferred *draft design direction for comparison*; no right to claim original-feature equivalence or Owner acceptance. The one remaining first-use real-human HOLD from the old jury still applies.

**DM opinion:** Agree. A simple native Android read-only scanner with truthful summary and cautious human review is a safer reconstruction candidate than porting the Python program or beginning with GPOS Pro's technical console.

**NEXT STEP:** Present P1 decisions for Owner design acceptance / amendment: (1) ordinary user default vs Pro default, (2) folder-first vs gallery-wide scan, (3) review-only Plan in first stage, (4) mobile screens, (5) first-icon identity remains unresolved. If accepted, the *next separate authority* would be to prepare a native Android source plan, not automatically build an APK.

**GPOS WILL DO:** Stop at P1 design decision gate. No background tasks claimed. Keep KeyGen separate. No installed APK, changed original, access to personal photos, cloud backup, real Grandma/Grandpa, or production credentials.

**YOUR ACTION RIGHT NOW:** Nothing is required just to receive this review; future design acceptance is the Owner's explicit choice.

**BONE WATCH:** Confirmed reusable problem classes: misleading UI affordance vs actual read-only effect; demo telemetry shown as live proof; incomplete scan status transparency. They fit existing UI Forge/Kirill, Farnsworth, and previous candidate-warning QA; **not newly promoted Bones or XP**.
