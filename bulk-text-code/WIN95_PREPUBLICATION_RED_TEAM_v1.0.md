# WIN95 v1.0 — Pre-Publication Red-Team Gate

**Date:** 2026-09-07
**Verdict:** RED / HOLD PUBLICATION

## Review team

- Deep specialists: **Scammer, Professor Farnsworth, Jenny, Tom** — 13 checks each.
- Random fresh-eye draw: **Maya, Chef, Kirill** — short independent passes.
- Jerry's prior final pass remains valid, but this gate deliberately searched for different classes of failure.

## Critical correlated findings

### RED R1 — Candidate behavioral proof gap
**Reviewers:** Professor Farnsworth, Jenny, Kirill

A syntactically valid candidate that immediately raises RuntimeError passed Staging=PASS, Rollback=PASS, Apply=APPLIED; installed execution returned 1.

**Required action:** Require candidate-specific behavioral compatibility proof in disposable staging before Proposal can reach Governed Apply. The verified harness may execute the candidate only inside constrained disposable staging.

### RED R2 — Approval/reviewer identity is not authenticated
**Reviewers:** Scammer, Tom, Kirill

The red-team generated a plain JSON approval naming 'Ilya / Publican' and listing required reviewers; Governed Apply accepted it.

**Required action:** Add an authenticated approval issuer/trust root (signed approval, OS-protected broker, or authenticated plugin/service) and per-reviewer attestation evidence. Until then Governed Apply should remain test-only.

### RED R3 — No cross-process Apply lock
**Reviewers:** Professor Farnsworth, Tom

No OS/file locking primitive is present. Journal checks protect prior/incomplete transactions but do not mutually exclude two processes starting concurrently.

**Required action:** Add a managed-root exclusive lock held from preflight through final journal/rollback.

### ORANGE R4 — Evidence/package chain is not fully self-inventorying
**Reviewers:** Jenny, Chef, Professor Farnsworth

Updater parent has no exact child-hash manifest; CD v0.7 MANIFEST has no per-file checksums.

**Required action:** Create a signed/hashed Updater BOM and CD SHA256 manifest; bind parent v1.0 evidence to exact child artifact hashes.

### ORANGE R5 — ACTIVE_VERIFIED freshness is not enforced
**Reviewers:** Professor Farnsworth

Changing Governed Apply last_verified_at to 2020-01-01 still produced Scanner state GREEN.

**Required action:** Add evidence age/freshness policy by risk, with CRITICAL/HIGH components expiring to YELLOW/HOLD rather than staying GREEN indefinitely.

### ORANGE R6 — Filesystem trust/durability is incomplete
**Reviewers:** Tom, Professor Farnsworth

No ACL/ownership trust validation and no directory fsync after atomic replacements were found.

**Required action:** For the real Windows host, verify ACL/owner on managed root/control files and use platform-appropriate durable replace/flush semantics.

### YELLOW R7 — Release/status semantics can confuse humans
**Reviewers:** Jenny, Chef, Kirill

Full Registry reports YELLOW from unrelated unfinished routines while Updater is labelled ACTIVE_VERIFIED; APPLIED currently does not prove candidate behavior.

**Required action:** Add an Updater-only release dashboard and redefine/clarify APPLIED/BEHAVIOR_VERIFIED states.

### YELLOW R8 — Minor lifecycle/reporting gaps
**Reviewers:** Tom, Maya, Jenny

No explicit approval revocation; reports may expose absolute internal paths; post-apply display name can be arbitrary if approved.

**Required action:** Add revoke list/token, report redaction mode, and semantic name/version binding.

## Reviewer scorecards

| Reviewer | Checks | Pass | Leaks |
|---|---:|---:|---:|
| Scammer | 13 | 11 | 2 |
| Professor Farnsworth | 13 | 8 | 5 |
| Jenny | 13 | 8 | 5 |
| Tom | 13 | 9 | 4 |
| Maya | 5 | 4 | 1 |
| Chef | 5 | 2 | 3 |
| Kirill | 5 | 3 | 2 |

## Individual leak findings — highest threat first

- **RED — Jenny JE06: Staging requires candidate-specific behavioral execution before PASS** — Staging can PASS with candidate syntax + known-good harness; broken-candidate reproduction confirms the gap.
- **RED — Kirill KI03: A person cannot impersonate the Publican by typing the right JSON values** — Disposable test-created approval JSON was accepted and allowed Apply.
- **RED — Kirill KI04: APPLIED means the new program's behavior was proven working** — A broken candidate reached APPLIED; this status currently means transaction/static checks succeeded, not candidate behavior.
- **RED — Professor Farnsworth PR10: A behaviorally broken candidate cannot reach APPLIED** — Disposable reproduction: Apply=APPLIED; installed candidate exit=1.
- **RED — Professor Farnsworth PR13: Apply has an OS/process-wide lock against concurrent writers** — No file/OS locking primitive found; journals detect prior transactions but not two simultaneous starters.
- **RED — Scammer SC12: Publican approval is cryptographically authenticated** — Current gate accepts a structured JSON record; no signature/trusted identity verification found.
- **RED — Scammer SC13: Individual reviewer attestations are authenticated** — reviewers_satisfied is a list of names; no per-reviewer signed evidence found.
- **RED — Tom TO08: Approval identity is authenticated beyond a literal name** — approved_by == 'Ilya / Publican' is a string comparison, not authentication.
- **RED — Tom TO12: Concurrent Apply processes are mutually excluded** — No cross-process lock; two distinct approvals could start before either journal is visible.
- **ORANGE — Chef CH03: CD package is self-inventorying with per-file hashes**
- **ORANGE — Chef CH04: Parent Updater exact child set is hash-bound**
- **ORANGE — Jenny JE10: Parent v1.0 has an immutable exact component-set manifest** — Parent source list is human-readable, not a hashed bill of materials.
- **ORANGE — Jenny JE11: WIN95 CD v0.7 has per-file checksum manifest** — CD MANIFEST records versions/results but no per-file SHA256 inventory.
- **ORANGE — Professor Farnsworth PR09: Atomic replacement is power-loss durable at directory level** — File data is fsync'd, but no directory fsync durability step was found.
- **ORANGE — Professor Farnsworth PR11: Parent Updater v1.0 is immutably bound to exact child hashes** — Parent record lists sources but no component-set/hash manifest.
- **ORANGE — Professor Farnsworth PR12: ACTIVE_VERIFIED evidence freshness is enforced by Scanner** — Evidence dated 2020-01-01 still scanned as GREEN.
- **ORANGE — Tom TO09: Managed-root/Registry/target ACL or ownership is validated** — No ownership/ACL trust check found before writes.
- **YELLOW — Chef CH02: Team can see an Updater-only release health result** — Global Registry YELLOW can obscure that the Updater component set itself is green.
- **YELLOW — Jenny JE09: Updater health is reported separately from unrelated Registry YELLOW routines** — Registry overall is YELLOW because C4/C5/NS/etc. are unfinished even though Updater children are GREEN.
- **YELLOW — Jenny JE13: Post-apply component display name is semantically constrained to the Proposal** — Apply only requires a nonblank registry_component_name_after; approval can bind a misleading arbitrary name.
- **YELLOW — Maya MA02: Reports avoid exposing internal absolute filesystem paths** — Journal/report fields include absolute managed-root/artifact paths; okay internally, but should be redacted before wider sharing.
- **YELLOW — Tom TO13: Approval can be revoked before expiry** — No revocation field/list/check found; bounded expiry exists, but no explicit emergency revoke mechanism.

## What remained strong

- Latest six Updater scripts compile.
- Registry Scanner: RED 0, HOLD 0.
- All six executable Updater child artifact hashes currently match their Registry evidence.
- Staging and Rollback evidence are hash-bound across handoffs.
- Path traversal/symlink protections, rollback-on-failure, replay detection, retained backups, and sealed transaction journals remain strong.
- Generic Governed Apply remains tooling-only and single-file; it does not become a Beerlicity production deployer.

## Publication decision

**Do not officially publish WIN95 Updater v1.0 to the team as finished yet.**

The mechanism is substantially stronger than before, but the three RED root causes must be resolved first:
1. candidate-specific behavioral proof;
2. authenticated approval/reviewer attestations;
3. cross-process exclusive Apply lock.

After those fixes: rerun these exact four specialist matrices, the three fresh-eye passes, and Jerry's final tiny-leak pass. Do not invent new test families unless the fixes expose a genuinely new risk.