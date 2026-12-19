# GPOS — Grandma Organs & Medicine Cabinet Recovery Map

**Recovered:** 2026-10-18. **Mode:** inventory/read-only; no phone installation, device pairing, cloud editing, or code deployment. **Status:** exact live registry and medicine list recovered; older body-style visual vocabulary partly recovered; no invented 'original' anatomy terminology.

## Historical Grandma System Evolution Dashboard (Library)
Original saved illustration: `GRANDMA System Evolution Dashboard.png`, headed **GPOS GRANDMA SYSTEM — CURRENT ORGANS + NEXT EVOLUTION**. The graphic separates the ANDROID SIDE (**HAND + EYES**), GRANDMA CORE ORGANS, and WINDOWS SIDE (**HAND + EXECUTION**). The graphics give `GRANDMA SUPERVISOR` a brain icon; `UNIVERSAL FINGER` a hand icon. It depicts:

- Android side: Universal Finger (UI actions, hand/eyes); Grandma PTT (credentialed file courier); Pocket Inspector (device info/diagnostics); Download Ingress (safe intake/quarantine); Remote Updater (scoped updates); GPOS APK Builder (Android build).
- Core: Grandma Supervisor (main coordination on Android); Grandma Relay (authenticated cloud bridge); Cloud/F1 Database (jobs, receipts, state, audit); Security & Identity (auth, signing and permissions).
- Windows side: Grandma 5G / Action Worker (Windows execution host); F1 Worker2 (queue/claim/receipt); Windows Maintenance Executor, Artifact Processor, and System Guard **planned**, not operationally proven by this illustration.
- Other recommended/planned extras in the graphic included Finger Doctor, Capability Registry, Recipe Library, Self-Healing Engine, Global Health Monitor and recovery/safety tools. Their presence in the design is **not** proof that they were deployed.

This saved visual is historical and cannot establish current live readiness. Inference, not an official original label: Pacemaker as “heart”, Relay as “nerves”, and Core as “brain” are useful lay explanations, but the visual specifically puts the *brain icon* on the Supervisor.

## 15 registered Pacemaker organs — actual Supabase 2026-10-18 database records

| Exact registered organ | Purpose | Medicine Cabinet linkage |
| --- | --- | --- |
| `grandma-core` | Native Android phone command/control brain | `grandma-core-observe` — enabled, observation only |
| `grandma-supervisor` | Installer/control supervisor, coordination | No direct Medicine Cabinet row |
| `grandma-relay` | Cloud/phone transport | Relay52, 53, 55 restart entries disabled; Relay85 cabinet entry still enabled and auto-allowed **but blocked in separate recovery policy layer** |
| `universal-finger` | Android eyes and hand | `finger-await-heartbeat` — enabled, observe/wait only |
| `grandma-ptt` | Historical optional phone courier | `ptt-courier-diagnose` — disabled |
| `termux-runtime` | Old phone execution runtime | No direct medicine row |
| `grandma-5g` | Windows ingress service | `grandma5g-diagnose` enabled, observe; `grandma5g-auth-repair` disabled and human-gated |
| `artifact-ingress` | Windows authenticated artifact receiver | `artifact-ingress-diagnose` enabled, observe |
| `remote-updater` | Bounded package updater | No direct medicine row |
| `f1-auth-bridge` | Signed factory authentication bridge | `f1-auth-contract-repair` enabled but human-gated, no automatic repair |
| `f1-worker2` | Windows action worker | `worker2-offline-diagnose` enabled, observe; `worker2-repair-gate` disabled |
| `apk-builder` | Android application build/sign factory | No direct medicine row |
| `cloud-control` | Cloud reachability | No direct medicine row |
| `gpos-storage` | Storage/workspace paths | No direct medicine row |
| `pacemaker-core` | Central heartbeat/probe scheduler | No direct medicine row; automatic cron schedule is currently OFF |

**Counts:** 15 registered organs; 13 cabinet treatment records; eight registered organ IDs have at least one treatment; seven have none. Names in the historical dashboard and live registry do not coincide one-to-one: Pocket Inspector and Download Ingress appear in the visual but not as separately registered Pacemaker organs, while `gpos-storage`, `termux-runtime` and `pacemaker-core` appear in the registry but not as their own visual cards. Do not treat these as missing app files or attempt to install each as an app.

## Actual Medicine Cabinet 0.3 records

| Organ | Exact treatment | Mode | Record currently enabled? | Auto allowed? |
| --- | --- | --- | --- | --- |
| Artifact Ingress | `artifact-ingress-diagnose` | OBSERVE | Yes | No |
| F1 Auth Bridge | `f1-auth-contract-repair` | HUMAN_GATE | Yes | No |
| F1 Worker2 | `worker2-offline-diagnose` | OBSERVE | Yes | No |
| F1 Worker2 | `worker2-repair-gate` | HUMAN_GATE | No | No |
| Grandma 5G | `grandma5g-auth-repair` | HUMAN_GATE | No | No |
| Grandma 5G | `grandma5g-diagnose` | OBSERVE | Yes | No |
| Grandma Core | `grandma-core-observe` | OBSERVE | Yes | No |
| Grandma PTT | `ptt-courier-diagnose` | OBSERVE | No | No |
| Grandma Relay | `relay52-reactivate` | REACTIVATE | No | Yes (dormant) |
| Grandma Relay | `relay53-reactivate` | REACTIVATE | No | Yes (dormant) |
| Grandma Relay | `relay55-reactivate` | REACTIVATE | No | Yes (dormant) |
| Grandma Relay | `relay85-reactivate` | REACTIVATE | **Yes** | **Yes**, but all eight separate recovery policies disabled |
| Universal Finger | `finger-await-heartbeat` | OBSERVE | Yes | No |

`private.gpos_medicine_meta` lists version 0.3 and status ACTIVE. This is table metadata, **not evidence of running treatment**. Pacemaker `cron.job` #4 was independently verified disabled after 2026-10-18 retirement; watchdog job #2 remained active. Former S20 FE `grandma_devices.enabled` was false. No stored commands were replayed or deleted. The Relay85 cabinet flag is a future reactivation hazard and should be reconciled in separate guarded QA; do not interpret this as currently executing.

## Current slow-phone reuse decisions — proposed, not installed

- **Keep in cloud/source:** signed device identity approval, command/receipt design, package-signature/hash verification, archived organ and cabinet logic, independent QA receipts. None requires an on-phone always-running task.
- **Maybe later on S8 after personal photos are independently backed up and verified:** a tiny manual status view; on-demand Grandma Core health check / Pocket Inspector-like view; manually initiated signed updater behind Owner approval. Require fresh identity and zero old commands.
- **Do not activate on S8:** background Relay polling, Termux worker, Finger accessibility automation, Supervisor auto-restarts, PTT courier, heavy continuous Pacemaker, Windows worker or universal remote control.
- **Future replacement phone:** qualify inherited code module by module and mint fresh identity/credentials; never reuse `grandma-s20fe` IDs, credentials, queued/claimed instructions or its disabled restart policies.

## Evidence and limitations

1. Saved Library image `GRANDMA System Evolution Dashboard.png`: historical original-design visual, reviewed directly 2026-10-18.
2. Supabase project `jovkiokgorpwfblcmyce`, read-only SELECTs of `private.gpos_pacemaker_organs`, `private.gpos_medicine_meta`, `private.gpos_medicine_treatments`, `private.gpos_pacemaker_recovery_policies` and `cron.job` on 2026-10-18.
3. Historical Library receipts `GPOS_FUTURE_GRANDMAS_SALVAGE_CHECKPOINT_2026-10-16.md` and `GPOS_GRANDMA_RETIREMENT_SALVAGE_2026-10-16.md` detail code preservation and old-device retirement.
4. No exact source for a fully human-anatomy-named roster beyond the saved diagram was located. Labels not actually present in that image are explicitly treated as *analogies*, not official reconstructed component names.
