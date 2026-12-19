# Marusya — GPOS CDU Calculator / Converter: Pressure is CORE

**Date:** 2026-11-20 (America/Toronto)
**Existing home:** `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/`
**Authority:** Owner correction in current conversation; additive product requirement for future Converter scope, not authorization for code/build/install or alteration of approved calculator v1.3.

## Owner decision and practical meaning
- **Pressure is mandatory, not optional.** Owner uses air pressure constantly at work in aircraft MRO. Earlier assistant proposal wrongly designated pressure an optional seventh category based on generic consumer utility and overlooked actual work relevance.
- Keep **Speed** in the application even though Owner personally uses it less. Do not silently drop Speed.
- Corrected planned core converter set: **Pressure, Length, Mass, Temperature, Volume, Area, Speed**. Exact tab implementation and final unit selection are not yet approved or built.
- Pressure starting units are **psi, kPa, bar, MPa**; **inHg** is a candidate for aviation use, to be confirmed if useful. Starting units are design recommendations, not yet an Owner-approved exhaustive list.
- When implementing pressure, keep correct dimensional conversions and clearly distinguish gauge from absolute pressure if such readings/labels are supported; no silent mixing of psi(g) and psi(a). That is an engineering caution, not a request to add extra UI now.
- The Owner's current accepted light CDU calculator look is protected; previous signed/installed v1.3 on Samsung S9 is separate. Latest recorded native UI field review has layout/overflow issues on HOLD, so do not claim the converter exists or current calculator UI fully passed native QA.

## Commands, specialists, evidence
- Jerry / PUMPKIN: repeated omission of practical work context and product requirement; correct product brief without overengineering.
- Marusya: this bounded additive record in the EXISTING calculator home, no new folder or parallel memory system.
- Marge/Jenny: future converter UI/function brief must make Pressure a core category; source-specific final geometry and implementation remain Owner-gated.
- Dobby/Gertruda/Bone Smuggler: candidate lesson that utility prioritization must use the Owner's actual working domain rather than generic market assumptions; dedupe/appraise, no Bone/XP.
- **Execution state:** document write only; no APK, Java source, UI, device, root folder, cloud or signing change.

## Next
When Owner separately authorizes converter engineering, recover this current decision first; present/implement pressure alongside the other six core categories, preserve the current installed app and approved styling, and use the existing Termux/Lil Baker direct-paste + canonical folder route. No product build authorized by this correction alone.
