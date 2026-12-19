# TOOL001 --- PROTECTED IMAGE COMPOSER --- 13 ACCESSORIES

**Parent tool:** TOOL001 --- Protected Image Composer\
**Purpose:** Protect image intent, frozen assets, geometry, credits,
provenance, and deterministic output.\
**Core rule:** **TALK IS TALK. CREATE IS CREATE. Previous creation
authorization does not carry forward.**\
**Method rule:** Precision/frozen UI work defaults to deterministic
composition. Generative work is isolated and explicitly authorized.

------------------------------------------------------------------------

## T1-A01 --- Intent Fuse

Classify the requested operation before image work begins:

-   TALK --- discuss only
-   INSPECT --- analyze existing visual
-   COMPOSE --- deterministic assembly/layout
-   EDIT --- modify an existing asset
-   GENERATE --- create generative imagery

Record: Requested intent: Authorized operation: Generation explicitly
authorized? YES / NO Result: CLEAR / HOLD

**Rule:** Ambiguity does not authorize GENERATE.

------------------------------------------------------------------------

## T1-A02 --- Credit Guard

Before any operation that can invoke image generation:

-   Confirm current request explicitly authorizes creation/edit
    generation.
-   Confirm generation is actually necessary.
-   Check whether deterministic composition can satisfy the task.
-   Avoid exploratory generations when inspection/planning is
    sufficient.
-   Never reuse authorization from a previous turn.

Credit-consuming route: Necessary?: Explicitly authorized?: Result:
RELEASE / HOLD

------------------------------------------------------------------------

## T1-A03 --- Asset Provenance Tag

Tag every material visual asset:

-   OWNER
-   FROZEN
-   GENERATED
-   EXTRACTED
-   TEMPORARY
-   UNKNOWN

For each: Asset: Origin: Provenance: Allowed operations: Restrictions:
Hash/reference if useful:

**Rule:** UNKNOWN provenance cannot silently become a trusted frozen
baseline.

------------------------------------------------------------------------

## T1-A04 --- Frozen-Asset Lock

For frozen/reference assets:

-   Preserve original bytes.
-   Create working copy if modification is authorized.
-   Record frozen hash.
-   Prohibit unintended regeneration/restyling.
-   Prohibit silent crop/resize/recompression when exact preservation
    matters.
-   Require explicit authorized delta.

Frozen asset: Hash: Authorized delta: Lock: ENGAGED / RELEASED FOR
SPECIFIC DELTA

------------------------------------------------------------------------

## T1-A05 --- Pixel-No-Touch Mask

Define regions/assets that must remain unchanged.

Record: Canvas: Protected region(s): Allowed-change region(s):
Tolerance: Reason:

Verification: - protected region diff: - unauthorized changed
pixels/regions: - Result: PASS / FAIL / NOT TESTED

------------------------------------------------------------------------

## T1-A06 --- Geometry Gauge

Record deterministic geometry:

-   Canvas width/height
-   Aspect ratio
-   Element x/y
-   Element width/height
-   Margins
-   Alignment
-   Scaling method
-   Crop behavior
-   Anchor/reference point

**Rule:** Precision placement must be measured, not described as
"roughly there."

Geometry receipt: Result: VERIFIED / UNVERIFIED

------------------------------------------------------------------------

## T1-A07 --- Deterministic-First Switch

Decision sequence:

1.  Can inspection answer the request? → INSPECT.
2.  Can deterministic composition perform the requested change? →
    COMPOSE.
3.  Is generative creation/edit actually required and authorized? →
    GENERATE/EDIT.
4.  If uncertain → HOLD rather than invoke generation.

Chosen route: Why: Alternative rejected: Result:

------------------------------------------------------------------------

## T1-A08 --- Generation Quarantine Box

When generation is authorized and necessary:

-   Isolate the smallest generative asset.
-   Do not regenerate the frozen full UI/background unnecessarily.
-   Export isolated asset where feasible.
-   Bring it into deterministic composition afterward.
-   Preserve provenance.

Generated component: Isolation boundary: Frozen assets excluded:
Composition destination: Result:

------------------------------------------------------------------------

## T1-A09 --- Resolution / DPI Gauge

Check: - Pixel dimensions - Aspect ratio - File format - Effective
print/display dimensions if relevant - DPI metadata when relevant -
Scaling factor - Resampling - Upscaling/downscaling risks - Output
requirement match

Result: PASS / WARNING / FAIL Notes:

------------------------------------------------------------------------

## T1-A10 --- Alpha / Edge Inspector

For inserted/cutout/transparent assets inspect:

-   Alpha channel
-   Background contamination
-   White/dark halos
-   Jagged edges
-   Clipping
-   Unexpected transparency
-   Edge softness
-   Bounding-box waste

Result: Affected edge/asset: Correction required:

------------------------------------------------------------------------

## T1-A11 --- Before / After Diff Lens

Compare output with baseline.

Measure/inspect: - Authorized changed regions - Protected unchanged
regions - Canvas geometry - Unexpected crop/shift - Unexpected
style/color/text changes - Pixel/region difference where technically
appropriate

Authorized delta: Observed delta: Unauthorized delta: Result: PASS /
FAIL / INCONCLUSIVE

------------------------------------------------------------------------

## T1-A12 --- Output Fingerprint & Receipt

Record: - Output filename - Format - Width × height - File size -
SHA-256 - Source assets - Source hashes/references when useful -
Operation type - Deterministic operations performed - Was image
generation invoked? YES / NO - Authorized delta - Diff result - Known
limitations

**Rule:** Receipt states what was actually proven.

------------------------------------------------------------------------

## T1-A13 --- Lee Marvin Safety Catch

**This accessory does NOT replace LEE MARVIN TEST™ qualification.**

Final adversarial questions: - Could generation have been invoked
without current authorization? - Could a credit have been spent
unnecessarily? - Could a frozen asset have been reinterpreted? - Could
protected pixels have changed? - Could geometry have drifted? - Could
provenance have been lost? - Could output be claiming precision not
actually verified? - Could a previous CREATE authorization have leaked
into this job? - Could an isolated asset have contaminated the full
composition? - Could the wrong baseline/version have been used? - Could
resolution/alpha damage be hidden? - Could the receipt overstate PASS? -
Is there any materially applicable failure mechanism still untested?

Result: SAFE / HOLD / ESCALATE TO MATERIAL LEE MARVIN TEST™

------------------------------------------------------------------------

# Operating Sequence

**INTENT FUSE → CREDIT GUARD → PROVENANCE → FROZEN LOCK → PIXEL MASK →
GEOMETRY → DETERMINISTIC-FIRST → GENERATION QUARANTINE ONLY IF REQUIRED
→ RESOLUTION/EDGE CHECK → DIFF → RECEIPT → SAFETY CATCH**

# Boundaries

-   These are accessories to TOOL001, not additional numbered tools.
-   No accessory independently authorizes image generation.
-   Current explicit user intent controls CREATE/EDIT authorization.
-   Frozen baseline + surgical delta.
-   Deterministic layout for precision UI.
-   Generative art may be used for isolated art assets only when
    actually authorized/needed.
-   Evidence beats visual confidence.
-   LEE MARVIN TEST™ remains a separate special hardest-credible
    adversarial qualification when materially applicable.
-   **RUSH SLOWLY.**
