# UI Forge M7 — Adaptive Runtime + Gate Engine

M7 upgrades UI Forge from a Reminder-specific clickable prototype gate into a portable, deterministic qualification engine.

## M7 capabilities
- preserves the frozen source contract; artwork is never rewritten by the gate engine;
- consumes the existing manual semantic-region JSON contract;
- uniform contain/cover scaling plus explicit stretch mode, with anisotropy gate;
- safe-area-aware coordinate transforms;
- multi-device/profile qualification;
- enabled-route completeness audit and duplicate-day-target detection;
- touch-target qualification with a separate dense-calendar-grid policy;
- interactive-overlap detection;
- explicit dynamic-render policies so changing pixels are not accidentally double-rendered over frozen artwork;
- deterministic JSON validation report;
- browser workbench with device-profile preview and route simulator;
- CLI validator for CI/bench use where Node is available.

## Deliberate non-capabilities
M7 does not infer semantics with OCR/AI, does not rewrite the reference image, and does not wire application persistence/business logic by itself. Those remain explicit downstream integration steps.
