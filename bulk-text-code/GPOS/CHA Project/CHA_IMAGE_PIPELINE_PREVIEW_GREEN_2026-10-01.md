# CHA IMAGE PIPELINE — PHASE-2 PREVIEW NERVE — GREEN

Date: 2026-10-01
Status: 🟢 LIVE / VERIFIED / BOUNDED PREVIEW ROAD GREEN
Scope: SMARTER FASTER / CHA Image Pipeline

## What was built

New fixed-token read-only action:
`GPOS_CHA_PHASE2_PREVIEW <TOKEN>`

Allowed tokens only:
- `A_FUN`
- `B_DESIGN`
- `C_SCENE`
- `CONTACT_SHEET`

No caller-supplied path, generic C:\CHA read, shell, RDC, or destructive action was added.

## Live nervous-system state

- Grandma Relay active: Relay25
- Relay25 SHA-256: `18740B44295673B41BE2D0CB34CF7AFAADA4463C196C76C74F829AC01CF1F6D1`
- Grandpa Bridge active: v1.10.8
- Bridge v1.10.8 raw source SHA-256: `8A5A022C41ECE766787AECC6F1BB9B505F4259182FD5F72A3BD41C135F462B0A`
- Bridge v1.10.8 staged SHA-256: `9F5BFDE4DE9E85371AB45A49CF0D83D71A3ED008A0FB2F67E0CE77ADBCFF9193`
- Delegated base remains pinned: v1.10.5 SHA-256 `7B90C806AD263AAA7EC57E445508AE85473CDC52501640EE00E7C5BB3CEE61BA`

## Preview behavior

The source PNG is never modified. The Bridge:
1. maps the fixed token to one exact known Phase-2 PNG path;
2. requires a real PNG signature and bounded source size;
3. hashes the untouched source;
4. creates a bounded PNG preview in memory only;
5. hashes the preview;
6. returns metadata plus preview payload through the existing Relay receipt road.

Current preview cap: 110,000 bytes.

## Live proof

### A_FUN
- source: 512x512, 410117 bytes
- source SHA-256: `0135E09617851D5F859DC1427ED01ED8D2669AECDF77C2F411897791D79F6817`
- preview: 192x192, 88043 bytes
- preview SHA-256: `C90BEA738CC5782723202D338CBD21AF72F04ED84CD874449C14743DB55525F6`
- inline preview rendered successfully in ChatGPT.

### B_DESIGN
- source: 512x512, 360493 bytes
- source SHA-256: `493160EA6516002CA75ED1C2EE697A49458AFEE029C32137A01EB5565EA81B3F`
- preview: 192x192, 75675 bytes
- preview SHA-256: `FCB2A1520B3421BD764A504A1FA4E0AED74BBD46B3C52C00C5B57DDF8E44EE64`
- inline preview rendered successfully in ChatGPT.

### C_SCENE
- source: 512x512, 393906 bytes
- source SHA-256: `6C5ECF65867BCB1BC0DBEEC559AF381ADFE5631267782E53369A01AECD83960F`
- preview: 192x192, 77025 bytes
- preview SHA-256: `1BB0F78CE1ED2D44083037B7BDB4BFA8205467AE664FB1FF635E53650E912D32`
- inline preview rendered successfully in ChatGPT.

### CONTACT_SHEET
- source: 1090x1174, 1576717 bytes
- source SHA-256: `73F64B96A319FD76C4BF877E656D03E7ED75CAA4AC8F72A2009DF73CFE2C65D6`
- preview: 178x192, 74173 bytes
- preview SHA-256: `1ADA3C5F524066BF66155DFB3545400CD16E3175D5FC0DFC90632844761F41B7`

## Negative / regression proof

- `GPOS_CHA_PHASE2_PREVIEW BAD_TOKEN` was rejected by Relay25 as `BAD_GRANDPA_ACTION` before reaching a generic path reader.
- Existing `GPOS_CHA_ORGAN1_TEST` rerun after final Bridge v1.10.8 activation: 10/10 PASS.
- Required marker preserved: `CHA_ORGAN001_LAB_GREEN`.

## Current consequence

The previous SMARTER/FASTER image-pipeline bottleneck — inability to inspect frozen Phase-2 outputs without Owner file carrying — is closed.

The next task is visual qualification of A/B/C against their frozen prompts and then deciding whether LCM DreamShaper v7 INT8 is usable as the first local no-credit Create artist or should be replaced/augmented.

## Crew receipt

- 🏺 Gertruda: currentness and exact Phase-2 specimen paths recovered.
- 🐭 Jerry: generic C:\CHA read remained blocked; bad-token path failed closed.
- 🧦 Dobby: preserved fixed artifact identities and source hashes.
- 🔬 NDT Guy: required source hash + preview hash + regression proof.
- 🩺 Plastic Surgeon: kept the transplant minimal and wrapper-based.
- 😏 Bone Smuggler: rejected widening generic filesystem authority.
- 📝 Marusya: this record is the continuation checkpoint.

## Bone Watch

Reusable bone: fixed-token preview transport can expose local visual artifacts to ChatGPT without generic filesystem read authority or Owner file carrying, while preserving source identity through hashes.

## PREVIEW PERSISTENCE CONTRACT — ADDED 2026-10-01

Owner requirement: a successful preview is not complete merely because the image was rendered transiently during tool execution.

New required behavior for every CHA preview request:
1. pull the bounded preview through `GPOS_CHA_PHASE2_PREVIEW <TOKEN>`;
2. preserve the returned PNG bytes as a conversation-visible artifact when the runtime permits it;
3. render/show that actual PNG inline in the chat in the same turn;
4. when the inspected target is UI rather than a standalone image, use a screenshot artifact as the fallback carrier;
5. do not report `PREVIEW GREEN` unless the Owner can actually see the persisted image in the conversation;
6. keep the existing fixed-token/read-only/security fences unchanged — no generic filesystem read, no caller path, no shell, no RDC.

Operational shorthand:
`PREVIEW = PULL -> PERSIST -> SHOW -> VERIFY VISIBLE`

This is an orchestration/presentation layer rule. The existing Relay25 + Bridge v1.10.8 image-byte transport does not need broader authority to satisfy it.
