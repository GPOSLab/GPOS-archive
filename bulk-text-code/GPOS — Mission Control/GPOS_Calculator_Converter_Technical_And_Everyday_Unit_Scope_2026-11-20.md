# MARUSYA — GPOS Calculator / Converter — Real Technical + Everyday Units (Owner correction)

**Date:** 2026-11-20, America/Toronto  
**Durable existing home:** `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/`  
**Class:** Additive product-requirement clarification; not code authorization, unit-list final approval, new product, build, install, release, or folder request.

## OWNER INTENT — practical meaning

Owner uses pneumatic/air-pressure measurements frequently in aircraft component MRO. **Pressure is CORE**, not optional, and **inHg (inches of mercury) belongs in the pressure unit list**. Owner clarified that the converter should cover **both relevant aircraft/component MRO technical measurements and everyday/household measurements**. More useful, dimensionally legitimate units are preferred over an arbitrarily tiny list; however, **NO THEATER**: avoid fake aviation functionality, bizarre novelty units, clutter, gratuitous submenus or utility bloat. Retain Speed even though personally lower priority. Do not restrict converter to the earlier generic six categories or treat the later list as frozen final approval. Do not reopen the frozen light CDU visual identity.

## Suggested practical unit catalogue — design proposal, not yet approved exact scope

- **Pressure / vacuum:** psi, kPa, Pa, MPa, bar, mbar, inHg, mmHg, inH2O, mmH2O. High priority, including low differential pressure and vacuum use cases. Use conventional factors / labelled reference conditions where applicable.
- **Torque:** N·m, lbf·in, lbf·ft, kgf·cm; common aircraft component work.
- **Precision length / dimension:** mm, cm, m, km, in, ft, thou/mil (0.001 in); everyday plus shop.
- **Force:** N, kN, lbf, kgf. Keep separate from mass.
- **Volumetric airflow/flow:** L/min, L/s, m³/h, CFM (ft³/min). Never imply SCFM/standardized flow converts to actual CFM without specified reference temperature and pressure.
- **Temperature:** °C, °F, K.
- **Mass:** mg, g, kg, oz, lb.
- **Volume:** mL, L, cups/tsp/tbsp and clearly distinguished US/Imperial pints/gallons.
- **Area:** cm², m², ft², hectares, acres.
- **Speed:** km/h, mph, knots, m/s, ft/min, KEPT by Owner.
- **Candidates if genuinely useful:** mechanical power (W/kW/hp), energy, electrical prefixes for resistance/capacitance, time, fuel economy, density. NOT a directive to implement all.

## Accuracy / engineering guardrails

- Gauge, absolute and differential pressure are **reference conventions**, not interchangeable quantities without reference inputs. psig ≠ psia by mere change of unit. Vacuum readings need explicit reference semantics.
- Never implicitly treat mass as force, N·m of torque as joules of energy, or CFM as SCFM without conditions.
- Use vetted factors and test positive/negative round-trips, formatting and precision; safety-critical work must follow the applicable CMM/AMM, test procedure and calibrated equipment, not a general-purpose converter as sole authority.
- Source context used for technical-unit feasibility: NIST pressure and gas-flow conversion tables and FAA AC43-6D altimeter/static-system pressure conversion example, plus published aircraft maintenance manual unit tables. These inform suggested choices; Owner's specific request is the primary product authority.

## CURRENT / HOLD / NEXT

**KEEP:** v1.3 S9 signed/installed light CDU calculator and protected approved palette; unresolved native layout/overflow field defects remain. **NEW:** broad practical technical + everyday converter scope; inHg specifically included, Pressure mandatory. **HOLD:** exact unit selection, converter UI and implementation until separate Owner engineering GO. No new folders, cloud, replacement factory, APK build/sign/install, or data modifications to existing app. **NEXT:** derive a restrained Calc / Convert layout within frozen CDU style, with Pressure readily discoverable and comprehensive practical conversions behind simple categories, when authorized.

**Jerry / FLYPAPER / PUMPKIN:** catch generic consumer-ranking bias, false novelty restrictions, and irrelevant aircraft-themed theatre. **Marge/Jenny:** preserve appearance; distinguish categories from useful convertible units and pressure reference. **Marusya:** bounded addendum in correct existing home, no new canonical hierarchy. **Dobby/Gertruda/Bone Smuggler:** candidate reusable discovery: prioritize real domain measurement needs plus everyday usefulness, balancing breadth and first-use clarity; appraisal pending, no Bone or XP.
