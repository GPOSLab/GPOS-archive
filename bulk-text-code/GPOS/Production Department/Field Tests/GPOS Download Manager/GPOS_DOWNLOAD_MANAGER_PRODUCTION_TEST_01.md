# GPOS DOWNLOAD MANAGER — PRODUCTION CYCLE FIELD TEST #1

**Date:** 2026-10-04
**Production slice:** MIXED — icon identity + one UI card + internal visual-direction refresh
**Source specimen:** Owner screenshot of current GPOS Download Manager UI
**Reference classification:** FUNCTIONAL REFERENCE ONLY. Existing colors, button pattern, spacing, typography treatment, grouping and visual language are NOT frozen.

## MARGE — MASTER BRIEF / FINAL CREATIVE DIRECTION

### Product mission
GPOS Download Manager is a practical file/media acquisition workstation. The design must make the user understand the operating sequence immediately:

**PASTE → ANALYZE → SELECT → DOWNLOAD → MANAGE**

### Desired personality
- purpose-built utility, not generic Android form;
- clear, confident and fast;
- slightly industrial / workshop feel without looking crude;
- calm enough for long download sessions;
- status and progress are visually obvious;
- primary action is unmistakable; secondary actions stay quiet.

### Functional anatomy to preserve
- HTTP/HTTPS URL input;
- Find / Analyze;
- browser-session / open-page function;
- detected-content filters: All Useful / Photos / Video / Audio;
- detected-result area;
- preview / stop preview;
- select visible / download selected;
- resume queue / cancel download;
- open file / open folder;
- download / adapter readiness status.

### Visual direction — deliberately different from current specimen
**Workbench Ticket** language:
- warm light neutral canvas instead of black/gray;
- deep navy/ink text and structural surfaces;
- signal-orange primary action/progress accent;
- rounded cards with asymmetric internal grouping rather than equal rectangular button rows;
- pill filters and compact icon-actions;
- one strong information card at a time;
- technical readiness/status reduced to a quiet footer strip;
- strong whitespace and clear section rhythm.

### Explicit rejects
- no gray-button wall;
- no equal visual weight for every action;
- no cloning current black/gray palette;
- no cloning current row/button pattern;
- no glossy/generic app-store styling;
- no decorative complexity that slows scanning.

### First design patient
One detected/download item card inside a compact redesigned mobile shell. This card becomes the visual DNA specimen for later full-screen redesign.

---

## JENNY — BLUE DRAGON TECHNICAL BRIEF

**Target producer:** Blue Dragon / Icon Maker
**Status:** READY FOR PRODUCER EXECUTION; producer runtime not claimed in this chat.

### Semantics
Communicate **download + controlled queue/file handling**, not merely a generic downward arrow.

### Required qualities
- recognizable at launcher size;
- one dominant silhouette;
- readable at 16/24/32 px via semantic micro variant;
- suitable for Android adaptive icon safe zone;
- visually related to the Workbench Ticket UI without copying its full card geometry;
- simple enough to remain distinct from browser, file-manager and cloud-sync icons.

### Concept direction
Use a **descending transfer arrow entering a compact tray/queue rail**, with a small offset stack/track cue to imply controlled downloads rather than one-time save. Favor solid geometry over fine lines.

### Palette relationship
- deep navy/ink base;
- signal orange as active transfer accent;
- warm off-white negative space where needed.

### Reject
- plain stock download arrow;
- cloud-download cliché as the sole idea;
- tiny multiple file sheets that collapse at micro sizes;
- gradients/gloss as the primary identity.

### Outputs expected from Blue Dragon
- editable master icon;
- 512px visual proof;
- Android legacy/adaptive family;
- semantic 16/24/32 micro variant;
- safe-zone and family validation receipt.

---

## JENNY — UI FORGE TECHNICAL BRIEF

**Target producer/checker:** UI Forge
**Status:** READY FOR PRODUCER/QUALIFICATION EXECUTION; UI Forge runtime not claimed in this chat.

### Device target
Primary reference: Samsung S20 FE logical portrait around **360 × 800**.

### Screen hierarchy
1. Compact title/identity row.
2. URL workstation strip: input + one dominant Analyze action.
3. Quiet secondary Browser-session action.
4. Detected-content filter chips.
5. One dominant result/download card.
6. Technical readiness footer.

### Result/download card anatomy
- media-type badge;
- filename/title;
- source/metadata line;
- progress or readiness state;
- progress bar when active;
- compact speed/ETA/size information;
- one primary contextual action;
- secondary actions reduced to icon/text controls.

### Interaction hierarchy
- Analyze = primary before results exist.
- Download = primary after a result is selected.
- Pause/Resume = primary while active.
- Cancel = destructive secondary.
- Preview/Open File/Open Folder = contextual secondary actions.

### Geometry / qualification requests
- verify primary CTA prominence;
- verify touch targets;
- verify no horizontal clipping at 360px logical width;
- verify filter chips remain readable;
- verify long filenames ellipsize/wrap safely;
- verify progress/status information does not collide;
- verify active/downloading/paused/completed states preserve card geometry;
- report any required size/spacing prescriptions rather than silently redesigning.

---

## DOBBY — DETERMINISTIC PROTOTYPE NOTE

A deterministic HTML/CSS specimen is permitted as a **prototype of Marge/Jenny direction**, not as a claim that UI Forge executed. It uses a generic system download mark only as an **ICON PLACEHOLDER** until Blue Dragon produces the real icon.

---

## CURRENT FACTORY STATE

- 🟢 Owner intent received.
- 🟢 Existing UI specimen classified: functional reference only.
- 🟢 Marge Master Brief complete.
- 🟢 Jenny Blue Dragon brief complete.
- 🟢 Jenny UI Forge brief complete.
- 🟢 Dobby prototype authorized by current design/build intent.
- 🟡 Blue Dragon live execution not reachable from this chat; no fake icon output.
- 🟡 UI Forge live execution not reachable from this chat; no fake UI Forge PASS.
- 🟡 Character QA waits for real producer output; Dobby prototype can receive bounded visual/fresh-eyes QA separately.

## NEXT EXACT HANDOFF
Run the Blue Dragon brief through the qualified Icon Maker road and the UI Forge brief through the qualified UI road when those runtimes are reachable. Preserve this packet as the common creative/technical truth so the two producers do not drift.

