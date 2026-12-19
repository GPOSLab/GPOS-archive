# 7%GR FRICTION RECORD — RUNTIME STARTUP HOOK

Date/time: 2026-09-12
Core version: current GPOS / 7%GR context
Domain/profile: Slime Factory synthetic child testing
Next job: future local subprocess/service children

## Manual step that caused friction
A Python child process intended to start a localhost service inherited an unrelated host startup hook/warmup. The service never reached bind/start and the test timed out.

## Why it mattered
It created a false-looking service-start failure unrelated to the child's actual provider/client logic.

## Repetition
- First observed occurrence in Slime Factory Test #3.
- Not yet proven repeated across other environments.

## Universal or domain-specific?
Unknown / environment-dependent candidate.

## Safe automation boundary
For bounded standard-library synthetic tests only, explicitly controlling interpreter startup (for example an isolated/no-site launch where appropriate) may reduce host contamination. Do not generalize this to production runtimes without separate evidence.

## Evidence
LAMB-003 first failed launch, followed by clean pass after isolated startup; same child logic then passed normal/negative tests, deliberate regression detection, remediation and fresh recovery.

## Decision
TEST AGAIN.

## 7% Stop Check
Building a universal runtime wrapper now? **No. Not yet.**
One occurrence is evidence of friction, not proof that new tooling is justified.
