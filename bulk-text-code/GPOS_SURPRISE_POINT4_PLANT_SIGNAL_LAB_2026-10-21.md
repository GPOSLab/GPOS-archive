# GPOS Surprise Expedition — Point 4: Plant electrical signalling → early-warning comparison

**Date:** 2026-10-21 (Owner-local)  
**Owner mission:** Continue surprise discoveries point by point, test real learning, no premature promotion.  
**Experiment scope:** OFFLINE / SYNTHETIC / DISPOSABLE. Not deployed to any app, source repository, Mission Pulse, Shaun Reliability Room, Grandpa, Grandma, or cloud monitor.  
**Custody:** Existing GPOS Donkeys Laboratory, Gertruda candidate finding; later Learning Runtime v0.5 ingestion NOT DONE.

## 1. Scientific fact and analogy boundary

Plants exhibit electrical signals (including action potentials and slow-wave potentials) and calcium waves involved in long-distance stress/wound responses, coordinated via multiple coupled mechanisms (ion channels, chemical/ROS signalling). They **do not have an animal nervous system**. The toy algorithm below is **only an engineering analogy** (corroborating weak signals and respecting persistence); it is not derived from or validated against plant recordings.

Source reviews:
- Barbosa-Caro & Wudick (2024), *Revisiting plant electric signaling: Challenging an old phenomenon with novel discoveries*, Current Opinion in Plant Biology 79, 102528. https://pubmed.ncbi.nlm.nih.gov/38552341/
- Li et al. (2025), *Electrical and calcium signaling in plant systemic defense: from local wounds to global responses*, New Phytologist, doi:10.1111/nph.70301. https://doi.org/10.1111/nph.70301

## 2. GPOS socket / existing capability

Potentially relevant existing organs: **GPOS Mission Pulse** (mission heartbeat age and stale status), **🐑 Shaun's Reliability Room** (REAL MISS / EXPECTED vs ACTUAL / re-proof), **Donkey Lab** (controlled tests), **Gertruda / Learning Runtime v0.5** (source evidence and prospective trial).

**No new alerting engine, scheduler, tool, monitoring daemon, department, gate, or auto-repair action**. This exercise compares read-only warning policies; it does not act on any system.

## 3. Frozen experiment design

- Three *fabricated* numerical signals sampled each simulated minute for 16 samples: `error_pct` (0–1), `queue_depth`, `heartbeat_age` (seconds). These are *not* actual GPOS logs or plant electrical measurements.
- 20 named deterministic scenario timelines: **8 development**, **12 pre-declared holdout**. Holdout contains **six labelled failures** and **six no-failure scenarios**. Cases come from manually constructed synthetic rules, not empirical sampling. Reproducible source and **all sensor values** included in `scenario_inputs.json`.
- A warning counts as **early detection** only if it begins 1–6 minutes before a labelled failure (synthetic minute 12). Warnings before that causal window, or on a healthy scenario, are nuisance alarms. Unknown input is independently noted; absence of sensor data is **not healthy state**.
- **Control A / simple:** warn immediately when any single signal exceeds a high absolute threshold (`error_pct >= .15`, `queue_depth >= 70`, `heartbeat_age >= 55`).
- **Control B / debounce:** same high single-signal criterion for 3 consecutive samples.
- **Candidate C / plant analogy:** 2 moderately abnormal signals (`error_pct >= .08`, `queue_depth >= 45`, `heartbeat_age >= 35`) for 2 samples, **OR** 1 extremely abnormal signal (`error_pct >= .23`, `queue_depth >= 90`, `heartbeat_age >= 70`) for 3 samples.
- Each warning method sees **identical input series**. No external services, file mutation outside disposable local test, retry automation, notification or live credentials.
- **Holdout limitation:** Cases and rule were written in the same source before initial execution; no parameter adjustment based on holdout performance occurred. This is a named, fixed synthetic evaluation set, **not a genuinely blind external prospective field study**.

## 4. Measured results from deterministic program

### Development set (4 failures, 4 healthy)

| Method | Early detected | Missed | Healthy scenarios with false alert |
|---|---:|---:|---:|
| Simple | 3/4 | 1/4 | 2/4 |
| Debounce | 2/4 | 2/4 | 0/4 |
| Multi-signal candidate | 3/4 | 1/4 | 1/4 |

### Fixed synthetic holdout (6 failures, 6 healthy)

| Method | Early detected | Missed | Healthy scenarios with false alert | Median lead among detected |
|---|---:|---:|---:|---:|
| Simple | **3/6** | 3/6 | **4/6** | 4 simulated minutes |
| Debounce | **2/6** | 4/6 | **2/6** | 2 simulated minutes |
| Multi-signal candidate | **3/6** | 3/6 | **1/6** | 3 simulated minutes |

- Candidate finds the **subthreshold dual-signal failure** that the simple threshold entirely misses.
- Candidate **fails** to anticipate a single-channel moderate queue problem, and produces no early warning for a rapid failure with only 1 minute of precursor signals. Simple threshold catches both of those in this set.
- Candidate **falsely warns** on healthy, correlated multi-signal stress. Correlation != incident.
- **Two holdout scenarios have 2+ unavailable sensors**. The input evaluation calls these *unknown*, never verified healthy. All three detectors miss the engineered outage in the all-sensors-missing case; this is a serious uncovered failure mode. A real design would need a distinct instrumentation-health/unknown warning path with its own false alarm study.
- A single nuisance spike 8 minutes ahead of a later failure is **not** credited as successful prediction, preventing an easy but false performance inflation.

**Comparison conclusion:** The candidate reduces healthy-case false alerts on these toy timelines versus the simple threshold **without improving synthetic early-failure coverage**. The simpler debouncer also reduces false alarms, but misses more labelled failures. Small, hand-crafted set; no statistically significant/generalizable superiority claim.

## 5. Independent test-oracle and mutation evidence

- Primary scenario runner: `plant_signal_lab.py` -> `evidence.json`, `scenario_inputs.json`.
- Contract unit suite: **25/25 PASS** (`test_run.txt`). Covers exact warning times, negative/healthy cases, false alarms, missed failures, unknown telemetry, disjoint scenario names/splits, determinism and early-window scoring.
- **Real test-oracle correction recorded:** original test asserted 6 minutes of lead for a two-minute persistence trigger. It actually alerts at minute 7 for failure at minute 12, giving **5 minutes lead**; the test expected value was corrected, not the detection algorithm. First suite run was **24/25**, corrected rerun **25/25**.
- Isolated mutation attack: replaced *two moderate cues* by *three cues* in **temporary source copy**, reran tests; **nonzero exit, 4 tests failed**, as intended (`mutation_failure.txt`). Original policy source unchanged.
- `independent_audit.py` recomputed detection/miss/false-alarm totals directly from published `evidence.json` result rows, independent of original aggregation: **PASS** (`independent_audit.txt`). This checks arithmetic/scoring, not the real predictive validity of fabricated labels.
- Source SHA-256 hashes are in `FILE_SHA256_MANIFEST.json` inside package; this proves local byte consistency if checked, not author authenticity.

## 6. Honest classification / not yet learned

**🟢 OFFLINE EXPERIMENT PASS** for reproducible synthetic comparison, tester mutation challenge and negative outcomes.  
**🟡 RESEARCH CANDIDATE** for contextual corroborated warnings.  
**🟠 REAL SYSTEM EFFECT UNPROVEN:** No live Mission Pulse data ingestion, no engineering intervention, no real GPOS outage prediction, no measured false-alarm burden, no cross-project prospective trial or approval to send automated notifications. Learning Runtime v0.5 not ingested, and Grandpa installation remains unqualified in the last inspected checkpoint.

Do not change Shaun alert thresholds, auto-fire Reliability cases, enable a new background monitor or promise outage avoidance based on this run. This experiment **does not justify replacing existing Mission Pulse staleness rules**.

## 7. Exact next proof (no unauthorized operations)

1. **Shaun + Ray** select one *already-existing, non-sensitive, redacted* Mission Pulse/Reliability sample if legitimately accessible, label historical incidents independently, and preserve each source/time/currentness.
2. **Jerry** check that test labels are blind to detector alerts, compare all simple baselines fairly and count false alerts **per healthy mission** as well as missed failures.
3. **Donkey Lab** run the frozen detector on real but read-only retrospective signals, not production; include sensor loss and benign correlated pressure.
4. **Marusya/Gertruda** record outcome and source hashes; only if it improves materially should the Owner consider a separately authorized candidate within existing Reliability logic.
5. **Learning Runtime v0.5** may later receive an approved evidence event and genuine *future*, distinct-mission prediction; no ingestion happened during this experiment.

**🦴 BONE WATCH — Found by: Owner's surprise learning mission; derived finding by GPOS/Donkey.**  
Candidate: Multi-signal persistence can trade fewer spurious warnings for missed fast/single-channel faults. **Keep as contextual candidate, not a proved Bone, Core change, or autonomous watchdog.**
