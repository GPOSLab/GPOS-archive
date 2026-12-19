# GPOS PROJECT STARTER PACK — CURRENT

**Date:** 2026-10-01  
**Status:** 🟡 BUILT / READY FOR FIRST FIELD USE  
**Classification:** reusable support gear; NOT TOOL008, not a department, not authority.

## PURPOSE
Start a real product with the minimum repeatable structure needed for clean continuation, testing, building, evidence, and release — without making the Owner type or recreate boilerplate.

## TRIGGER
When the Owner clearly starts a new product/project, GPOS should first check for an existing project/current home. If none exists and project creation is authorized, use the smallest suitable Starter Pack profile.

## CORE RULE
**LATEST APPLICABLE CURRENT STATE MUST TRAVEL WITH THE PROJECT.**
Newest verified/current state wins over older history. History remains evidence; it does not downgrade the active project.

## MINIMUM PROJECT SKELETON
Create only the parts the project actually needs:
- `PROJECT_CURRENT.md` — current state/LKG/open/next/evidence boundary.
- `README.md` — what the product is, target user/platform, how to resume/build at a human level.
- `BUILD_MANIFEST` — only when there is an actual build road/toolchain.
- `TESTS/` or acceptance section — smallest falsifiable acceptance criteria.
- `EVIDENCE/` or receipts home — hashes/build/test/runtime proof as applicable.
- `RELEASES/` — only after a real release candidate exists.

Do not generate empty-folder theatre merely to satisfy the template.

## STARTER PROFILES
### GENERAL
Use for research/tool/desktop/general projects. Current + README + acceptance/evidence as needed.

### ANDROID
Adds application/package identity, min/target SDK, build road candidate (PPF/APK Builder as applicable), TOOL002 proof-layer tracking, install/device/function separation.

### ACTOR / CLOUD WORKER
Adds runtime/package identity, input/output contract, source preflight, hosted-runtime proof boundary, deployment/release receipt as applicable.

### DESKTOP / LOCAL TOOL
Adds runtime/OS dependency assumptions, executable/package build path, local-device proof boundary, rollback/LKG.

## PROJECT_CURRENT TEMPLATE
Required fields, kept compact:
- PROJECT / PRODUCT
- STATUS + dynamic completeness when active
- LATEST APPLICABLE CURRENT STATE
- LAST KNOWN GOOD
- CURRENT ARTIFACT/SOURCE IDENTITY when material
- VERIFIED / EVIDENCE CLASS
- FAILED / HOLD / KNOWN DEFECTS
- FROZEN / OWNER-APPROVED DECISIONS
- OPEN ITEMS
- NEXT EXACT ACTION
- AUTHORITY / HUMAN GATES
- ROLLBACK / predecessor lineage when material

## ROUTING
Starter Pack does not decide the technical road by itself. After the project exists: TOOL005 establishes currentness; TOOL006 chooses the smallest qualified road; project-specific tools/builders do the work; Marusya records material state.

## ANTI-BLOAT
- Existing project? Resume it; do not create a second project shell.
- Existing CURRENT home? Update it; do not create a duplicate CURRENT.
- No build manifest until build machinery is relevant.
- No release structure until a release candidate exists.
- No new numbered tool.

## FIRST-FIELD-PROOF CONDITION
A new real project must be started from this pack and later resumed in a different session without the Owner reconstructing boilerplate/current state.
