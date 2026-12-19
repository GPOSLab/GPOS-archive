# GPOS FACTORY F1 — CHA IMAGE JOB TEMPLATE v1

**Status:** ACTIVE / CANONICAL  
**Template ID:** `CHA_IMAGE_JOB`  
**Version:** 1

## Owner rule
The Owner should normally provide only the image idea in plain language. F1 resolves technical details automatically. Do not turn ordinary CHA use into a questionnaire.

Examples:
- `CHA, paint me a red apple on an old wooden table.`
- `CHA, make me a little lighthouse in a storm.`
- `Try my machine on a greenish-yellow beer can marked GPOS Brewery outside in the sun.`

Follow-up questions are reserved for genuinely missing or ambiguous information that prevents execution.

## Canonical road
`OWNER REQUEST -> F1 JOB RESOLUTION -> QUALIFIED CHA WORKER -> PNG -> SOURCE HASH -> PREVIEW -> PREVIEW HASH -> CHAT VISUAL -> KEEP/REJECT -> RECEIPT`

## Hard rules
- The image must be produced by CHA.
- Do not silently substitute ChatGPT Image Creator or any other external generator.
- No paid provider is required by the canonical lane.
- Preserve the original CHA output.
- Canonical output is PNG unless a later qualified template version changes this.
- Record worker/backend/model/version and seed when available.
- Bind preview to the exact source image.
- Owner should not be required to manually carry files between devices.

## Machine gate
Before presenting the image as a valid candidate, F1 checks:
1. output exists;
2. image decodes;
3. MIME/type is acceptable;
4. dimensions recorded;
5. exact source SHA-256 recorded;
6. preview produced;
7. preview SHA-256 recorded;
8. preview is bound to exact source;
9. execution receipt exists.

Failure means HOLD, not substitution.

## Human gate
After machine GREEN, show the actual CHA preview in chat.

Owner decision:
- `KEEP`
- `REJECT — <reason>`

Decision is bound to the exact source SHA-256. A rejected image must keep its reason. No milestone promotion occurs before the required human gate.

## Typography note
Current local CHA artist declares `native_typography=false`. Owner-requested text is still passed to CHA, but exact spelling is treated as a stretch capability test until typography is separately qualified. Poor lettering does not automatically invalidate otherwise successful composition/subject recognition.

## Failure behavior
- Worker unavailable -> HOLD.
- Transport damaged -> repair smallest broken seam.
- Preview unavailable -> HOLD visual gate.
- Never swap in a different image generator without explicit Owner direction.
- Preserve already-GREEN machinery.

## Future operating behavior
The Owner should not need to choose JSON vs SQL vs short ticket vs long ticket. Those are internal representations. F1 chooses and stores the appropriate representation automatically.

The normal Owner experience is simply:

> `CHA, paint me ...`

and then F1 handles the machinery.

## First resolved specimen
`GPOS_BREWERY_CAN_TEST_01`

Owner request: a greenish-yellow aluminum beer can labeled `GPOS Brewery`, standing upright on an outdoor table on a sunny day.

The request is registered under this template as the first canonical F1 CHA image-job specimen.
