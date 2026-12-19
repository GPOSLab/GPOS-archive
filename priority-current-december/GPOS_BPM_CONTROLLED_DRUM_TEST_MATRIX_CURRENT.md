# GPOS BPM CONTROLLED DRUM TEST MATRIX — CURRENT

**Date:** 2026-09-14  
**Status:** 🟢 OWNER-AUTHORIZED TEST INPUT PLAN / USE NOW  
**Project:** Ambient / rehearsal-room BPM detector  
**Source:** Owner's electronic-drum + metronome recording capability  
**Purpose:** Create controlled, known-ground-truth audio that complements the existing messy live/concert Field Batch 01.

## 1. WHY THIS EXISTS

Field Batch 01 is valuable because it contains real-world ambiguity, crowd/speech contamination, section changes, competing pulse layers, and phone-room acoustics. Its weakness is that exact musical ground truth is not always known.

The electronic-drum library supplies the opposite side:

**KNOWN BPM / KNOWN PATTERN / KNOWN CHANGE → RECORD THROUGH REAL PHONE/ROOM PATH → RUN DETECTOR → COMPARE OBSERVED BEHAVIOUR TO KNOWN TRUTH.**

Do not replace Field Batch 01. Use both:

- **FIELD BATCH** = realism / mess / unknown or partly-known truth.
- **CONTROLLED DRUM MATRIX** = isolation / known truth / cause-and-effect.

## 2. CORE RECORDING RULE

Change **one main variable at a time** whenever practical. Preserve:

- exact target BPM;
- meter / grouping;
- subdivision;
- instrument(s);
- accent pattern;
- dynamics;
- room/distance condition;
- intentional timing behaviour;
- any planned tempo change and its timing.

Raw phone recordings are preferred. Do not clean, normalize, trim, or process unless a later test explicitly requires a processed variant.

## 3. TEST FAMILIES

### A. Fixed-BPM ground-truth references
Suggested anchors: 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 180, 200 BPM.

Variants:
- metronome/click only;
- kick only;
- snare only;
- closed hi-hat only;
- ride only;
- full simple groove.

Primary question: **Can the detector identify a stable known pulse at all?**

### B. Dynamic tempo tracking
Record known changes such as:
- gradual accelerando;
- gradual ritardando;
- 60→180 BPM sweep;
- 180→60 BPM sweep;
- staircase changes (60→80→100→120→140);
- small changes (120→122→124→126);
- sudden jumps (80→120, 120→80, 100→160→100);
- alternating nearby values (100↔105).

Primary questions:
- tracking lag;
- lock/unlock/relock behaviour;
- overshoot;
- smoothing delay;
- half/double-time jumps during change.

### C. Subdivision invariance
At one fixed BPM record:
- whole notes;
- half notes;
- quarter notes;
- eighth notes;
- sixteenth notes;
- eighth-note triplets;
- sixteenth-note triplets;
- controlled subdivision changes while BPM stays fixed.

Primary question: **Does the detector preserve the underlying BPM instead of locking to note density?**

### D. Meter / beat-group invariance
At one fixed underlying BPM record cycles of:
- 1, 2, 3, 4, 5, 6, 7, 8, 9 beats;
- strong beat-1 accent;
- weak/no beat-1 accent;
- 5 as 3+2 and 2+3;
- 7 as 2+2+3, 3+2+2, 2+3+2;
- 9 as 3+3+3 and other comfortable groupings.

Primary question: **Does the detector follow pulse rather than higher-level accent grouping?**

### E. Same BPM, different musical feel
At one fixed BPM, especially 120 BPM:
- straight groove;
- halftime feel;
- double-time feel;
- shuffle;
- sparse groove;
- busy groove;
- triplet feel.

Primary question: **Can musical feel change without falsely changing reported tempo?**

### F. Instrument-dependence / carrier analysis
Build and remove layers:
- kick only;
- kick + snare;
- kick + snare + hats;
- full kit;
- full groove minus kick;
- full groove minus snare;
- full groove minus hats.

Primary question: **Which source actually carries the detector's lock, and does the result become fragile when that source disappears?**

### G. Kick-pattern stress
- quarters;
- 1 and 3 only;
- syncopated kick;
- double-kick eighths;
- double-kick sixteenths;
- short double-kick bursts;
- continuous double-bass under a slower backbeat.

Primary question: **Does rapid kick activity cause subdivision/double-time capture?**

### H. Snare / ghost / transient stress
- backbeat on 2 and 4;
- snare every beat;
- snare eighths;
- ghost-note-heavy groove;
- loud accents + quiet ghosts;
- rolls;
- flams.

Primary question: **Does transient density or dynamic contrast destabilize pulse selection?**

### I. Hi-hat / cymbal stress
- quarters/eighths/sixteenths;
- open hat every 4th or 8th note;
- accents every second or third note;
- alternating open/closed;
- continuous ride;
- ride bell;
- crash every bar;
- cymbal wash over stable groove.

Primary question: **Can sustained/high-frequency or repeated cymbal energy hijack onset/pulse tracking?**

### J. Dynamics invariance
At fixed BPM/pattern:
- very soft;
- normal;
- loud;
- crescendo;
- diminuendo;
- changing accent position;
- ghost notes near room-noise level.

Primary question: **Does amplitude change alter tempo estimate or only confidence?**

### K. Human timing tolerance
- tightly click-aligned;
- normal human groove;
- deliberately rushing;
- deliberately dragging;
- alternating ahead/behind click;
- one missed beat;
- one extra hit;
- deliberate small wobble around target BPM.

Primary questions:
- tolerance to natural microtiming;
- when confidence should fall;
- whether the detector follows real tempo or individual mistimed hits.

### L. Silence / recovery
- play 10s → silence 5s → resume;
- miss one beat;
- silence one bar;
- silence four bars;
- stop at BPM A → restart at BPM B;
- sparse isolated hits.

Primary questions:
- unlock timing;
- stale-number persistence;
- relock time;
- wrong carry-over from old BPM.

### M. Fills / section-change stress
- simple fill every 4 bars;
- full-bar sixteenth fill;
- triplet fill;
- tom fill across bar line;
- crash-ending fill;
- frequent fills;
- deliberately excessive/nonstop fills.

Primary question: **Can short non-representative rhythmic events disturb a stable tempo lock?**

### N. Competing-pulse / polyrhythm attacks
When comfortable:
- 3 over 2;
- 3 over 4;
- ride accents every 3 notes over 4/4;
- hands imply one grouping while feet imply another;
- slow backbeat with fast subdivision layer.

Primary question: **When multiple legitimate periodic layers exist, which pulse wins and why?**

### O. Odd / changing meters
- 3/4;
- 5/4;
- 6/8;
- 7/8;
- 9/8;
- 11/8 if comfortable;
- 4/4→3/4;
- 4/4→7/8;
- changing meter while preserving the same underlying eighth-note rate.

Primary question: **Can meter change independently of underlying tempo?**

### P. Genre-like drum-only patterns
Examples as comfortable:
- rock;
- hard rock;
- metal;
- thrash;
- punk;
- pop;
- funk;
- disco;
- reggae-ish one-drop;
- shuffle/blues;
- ballad;
- progressive/odd-meter;
- blast-beat style;
- drum-and-bass-style fast pattern.

Primary question: **Do genre-specific rhythmic densities create repeatable detector biases?**

### Q. Room / microphone-path stress
Repeat the same known groove:
- phone close;
- ~1 m away;
- across room;
- phone facing toward vs away;
- module volume low/normal/high;
- door open/closed if useful;
- quiet background music;
- talking over drums;
- TV/room noise;
- irregular clapping/noise.

Primary question: **How much does the real acoustic path degrade correctness/confidence?**

### R. Short-window lock-time tests
Same known groove/BPM with usable segments of roughly:
- 1s;
- 2s;
- 3s;
- 5s;
- 10s;
- 20s+.

Primary question: **What is the minimum evidence window before a trustworthy display is possible?**

### S. Long stability
At fixed target BPM:
- 1 minute;
- 3 minutes;
- 5 minutes when practical.

Primary questions:
- false jumps over time;
- confidence drift;
- lock stability;
- recovery from occasional human variation.

### T. Combined 'evil' sequence
One intentionally hostile continuous recording, for example:

**120 straight → 120 halftime → 120 double-time feel → 120 triplets → 3-over-4 accenting → heavy fills → silence → restart 90 → accelerate to 150 → return 120.**

Purpose: integrated stress only after simpler families establish which mechanisms are already understood.

## 4. PRIORITY — FIRST 13 CONTROLLED RECORDINGS

Do not require the whole catalog before learning begins. First useful batch:

1. 60 BPM fixed clean reference
2. 90 BPM fixed clean reference
3. 120 BPM fixed clean reference
4. 160 BPM fixed clean reference
5. 60→180 gradual sweep
6. 80→140 sudden jump
7. 120 straight groove
8. 120 halftime feel
9. 120 double-time feel
10. 120 triplet/subdivision challenge
11. 120 odd grouping / 7-beat example
12. 120 normal human groove
13. 120 deliberately hostile fills/noise example

This set is **priority**, not a hard limit. Additional recordings are accepted whenever naturally convenient.

## 5. FILE NAMING

Preferred pattern:

`<BPM-or-range>_<meter/grouping>_<pattern>_<condition>.m4a`

Examples:
- `120BPM_4-4_straight_close.m4a`
- `120BPM_halftime_far.m4a`
- `80-160BPM_gradual_up.m4a`
- `120BPM_7-8_2-2-3.m4a`
- `120BPM_triplets_talking-over.m4a`

If exact transition timing matters, note it in the upload message or companion note.

## 6. ACCEPTANCE / MEASUREMENT FIELDS PER SAMPLE

For each analyzed sample, preserve where applicable:
- known target BPM or BPM-vs-time truth;
- meter/grouping;
- intended subdivision;
- detector estimate over time;
- absolute BPM error;
- half/double/subdivision false lock events;
- time-to-first-lock;
- time-to-relock after change/silence;
- confidence over time;
- wrong-confident-output events;
- notes on room/noise/interference;
- whether the failure mechanism is new, repeated, or already covered.

## 7. GPOS SOCKETS — STRENGTH EXISTING MECHANISMS FIRST

This matrix does **not** create 20 new gates.

Use it as natural evidence for existing machinery where it genuinely fits:

- **Snapshot + Behaviour / Differential Triage** — static reading + behaviour over time.
- **Recurring Defect Prevention / Learn-Once** — repeated failure classes should become recognized and handled better.
- **Ambient Bone-Dust Watch** — new samples may reveal reusable learning without Owner prompting.
- **What-If / gate-ore input pattern** — Owner-built musician chains may expose decision logic; dedupe before admission.
- **Upgrade Visibility / Learning Receipt** — distinguish proposed vs applied vs verified improvements.
- **Stage-2 Maturity / Promotion Readiness** — stronger claims require diverse natural evidence, not sample-count inflation.
- **A/B/C / Full Gate where material** — especially context, conflicting candidate pulse layers, current evidence, and bounded reconciliation.

## 8. CROSS-PROJECT TRANSFER RULE

A music finding stays music-specific first.

Only abstract it when there is a reusable mechanism:

**MUSIC FINDING → REMOVE DOMAIN WORDING → IDENTIFY UNDERLYING MECHANISM → CHECK CURRENT GPOS/BONES/CRATE → REUSE/MERGE IF COVERED → TEST NATURALLY IN A MATERIALLY DIFFERENT PROJECT → STRENGTHEN MATURITY ONLY IF IT SURVIVES.**

Examples of potentially transferable mechanisms:
- static accuracy ≠ dynamic tracking accuracy;
- one-variable-at-a-time controlled testing;
- base signal can be confused by grouped/higher-level patterns;
- confidence should respond to ambiguity rather than force a definitive answer;
- recovery after interruption matters separately from steady-state accuracy.

No cross-project universality is claimed merely because the mechanism worked in BPM.

## 9. OWNER ROLE / DOMAIN AUTHORITY BOUNDARY

The Owner is the primary musician/domain expert for intended rehearsal behaviour, realistic musical scenarios, and what a useful/embarrassing/wrong result feels like in practice.

GPOS/DM translates those musician chains into technical test specifications, evidence fields, software/DSP questions, and existing GPOS sockets. It must not overwrite musician-domain reality with a software-only assumption.

## 10. LAST CALL / ANTI-BLOAT

- Do not manufacture recordings solely to increase counts.
- Do not create a new gate for every rhythm idea.
- Do not promote from repeated variants of the same failure mechanism.
- Prefer **new failure mechanism / materially different evidence / useful boundary discovery** over raw quantity.
- The project goal remains a detector trustworthy enough for real rehearsal use, not a giant benchmark encyclopedia.

**FAST SHORTHAND:**

**KNOWN TRUTH → CONTROL ONE VARIABLE → RECORD REAL ACOUSTIC PATH → MEASURE OVER TIME → CLASSIFY FAILURE/PASS → CHECK EXISTING HOME → STRENGTHEN BEFORE INVENT → LEARN → REPEAT ONLY WHEN NEW VALUE EXISTS.**
