# GPOS — OpenVenice read-only archaeology | 2026-12-02
Status: YELLOW candidate methods; no integration, executable qualification, deployment or award. Existing Ralphie and GPOS remain unchanged. This is an additive research handoff, not a canonical state replacement. No private conversation data is included.

## Donor and provenance
Independent project: https://github.com/nikshepsvn/openvenice (README identifies MIT; standalone LICENSE URL could not be retrieved, verify licence and pin commit before copying). Four raw source files inspected through web retrieval; container raw download failed DNS resolution. No exact local donor bytes or commit hash preserved. Links are mutable master-branch references.

## Candidate methods and recipients
- https://github.com/nikshepsvn/openvenice/blob/master/src/lib/stream.ts — incremental UTF-8/SSE parsing, cancellation, malformed chunks tolerated. Ralphie/Qwen cockpit: distinguish complete, cancelled, malformed and truncated output; test split multibyte text and CRLF, missing terminal marker; UI cancel does not prove worker stopped.
- https://github.com/nikshepsvn/openvenice/blob/master/src/lib/workflow-validator.ts — required inputs, dangling edges, type compatibility, self-loops and cycles. TOOL006/Mario/UFO: compare with existing validation first; additionally require permission, exact version, valid artifact and recipient contract. No authority inferred from graph validity.
- https://github.com/nikshepsvn/openvenice/blob/master/src/lib/workflow-engine.ts — topological levels, parallelism, polling ceiling. Fairies/Production Cycle: separate dependency readiness from authorization; cap concurrent local work by device budget; avoid blindly retrying side effects. Actual execution is Venice API dependent, not an offline worker.
- https://github.com/nikshepsvn/openvenice/blob/master/src/lib/safe-storage.ts — catches quota failures, prunes arrays, may remove persisted state. ORANGE: reject direct transplant for protected memory. Preserve prior state and explicit storage-full HOLD; archive only through approved policy.

## Wider reference sources
https://github.com/veniceai/skills — on-demand skill contracts, model capability routing, errors.
https://github.com/veniceai/venice-cli — README documents MIT, validation of options and pre-charge cost ceiling; cloud API required.
https://github.com/veniceai/api-docs — machine-readable API specification.

## Proposed next action
Read-only CELLAR comparison against current TOOL006, UFO and Ralphie contracts. Then, if owner approves, qualify a minimal streaming or graph-validation fixture without network, device changes or production data. Check licences and exact source pins before import. No Grandpa or Grandma access used.

## Bone watch
Candidate methods: streaming completion truth; dependency validity versus authority; bounded parallelism; storage exhaustion must not silently destroy continuity. Dedupe before appraisal. No Bone/XP issued. No canonical file updated.
