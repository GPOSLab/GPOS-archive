# MARUSYA — GPOS Calculator / Converter — Real Technical + Everyday Units (Owner correction)

**Date:** 2026-11-20, America/Toronto  
**Durable existing home:** `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/`  
**Class:** Additive product-requirement clarification; not code authorization, unit-list final approval, new product, build, install, release, or folder request.

## OWNER INTENT — practical meaning

Owner uses pneumatic/air-pressure measurements frequently in aircraft component MRO. **Pressure is CORE**, not optional, and **inHg (inches of mercury) belongs in the pressure unit list**. Owner clarified that the converter should cover **both relevant aircraft/component MRO technical measurements and everyday/household measurements**. More useful, dimensionally legitimate units are preferred over an arbitrarily tiny list; however, **NO THEATER**: avoid fake aviation functionality, bizarre novelty units, clutter, gratuitous submenus or utility bloat. Retain Speed even though personally lower priority. Do not restrict converter to the earlier generic six categories or treat the later list as frozen final approval. Do not reopen the frozen light CDU visual identity.

## Suggested practical unit catalogue — design proposal, not yet approved exact scope

- **Pressure / vacuum — CORE:** Pa, kPa, MPa, bar, mbar, psi, mmH₂O, cmH₂O, inH₂O, mmHg, cmHg, inHg. Both metric and imperial; include water-column and mercury-column pressure, with conventional reference conditions labelled when needed. Pressure type (gauge/absolute/differential) must not be silently mixed.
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

## 2026-11-20 Owner follow-up — METRIC + IMPERIAL THROUGHOUT (CURRENT)

**Owner direction:** Pressure must include measurements **in centimetres**, and the converter must support **both metric and imperial families for every practical category**, not a metric-only or imperial-only app. This is an accepted breadth requirement; the full exact unit catalogue remains a design proposal until implementation review.

- **Correction after source check:** The Owner reports pressure results stated in **centimetres** in air-pressure work. We have NOT inspected the actual instrument scale or CMM, so its specific pressure convention is **UNKNOWN**, not automatically water or mercury. **cmH₂O** (water column), **cmHg** (mercury column), and **kgf/cm²** (force per area, sometimes marked kg/cm²) are distinct legitimate pressure units involving centimetres. Bare `cm` alone is only a length and cannot unambiguously specify pressure. Keep cmH₂O and cmHg as confirmed converter options and add kgf/cm² as a vetted technical candidate; never infer which one the Owner uses without real equipment/CMM evidence.
- **Pressure:** Pa/kPa/MPa/bar/mbar + psi; mmH₂O/cmH₂O/inH₂O + mmHg/cmHg/inHg. Important low-pressure/differential-pressure use cases and vacuum ranges should remain easy to find.
- **Torque:** N·m and N·cm / N·mm where practically useful, alongside lbf·in and lbf·ft; kgf·cm may remain a useful additional technical unit. No torque/energy confusion.
- **Force:** N/kN with lbf; **length:** mm/cm/m/km with in/ft/yd/mi and shop thousandths of an inch.
- **Flow:** L/min, L/s and m³/h alongside ft³/min (CFM). Distinguish actual from standardized flow; do not assume CFM=SCFM.
- **Temperature:** °C, K and °F; **mass:** mg/g/kg and oz/lb; **liquid volume:** mL/L and US/Imperial fl oz, cups, pints, gallons with jurisdiction clearly labelled.
- **Area:** cm²/m²/km² and in²/ft²/yd²/acres where useful; **speed:** m/s and km/h alongside mph, knots, ft/min. Keep speed per earlier Owner direction.
- **Other practical categories (if selected):** use sensible metric/imperial equivalents (e.g. W/kW and hp, J/kJ and BTU, g/cm³ or kg/m³ and lb/ft³). This is not permission for novelty units or an endless catalogue.
- **User interface:** the same simple From → To conversion flow must allow either measurement system on either side; no separate 'metric-only' or 'imperial-only' calculators, and no extra folder/build route. Preserve approved light CDU style.
- **Scope:** documentation/current-product clarification only. Existing signed/installed S9 Calculator v1.3, the frozen visual palette, known layout/overflow HOLD, signing and install gates are unchanged. No code, APK, installation, folder, or cloud action authorised by this note.

**Jerry:** previously omitted the centimetre-based pressure measurements; now explicitly present and named correctly. **Marusya:** supersedes the earlier shorter Pressure bullet for future product planning while retaining its provenance and wider guardrails. **Dobby/Gertruda/Bone Smuggler:** useful reusable candidate: every practical converter category should be audited for both metric and imperial everyday/workshop coverage, not awarded as Bone/XP.

## 2026-11-20 FLYPAPER — Checked centimetre pressure conventions, not guesses

**Trigger:** Owner challenged a generic claim that air-pressure test results could not simply be 'in centimetres' and asked for an actual technical check. Previous wording overstated certainty about which liquid the Owner's particular test uses. **Actual instrument/CMM remains unavailable**, so no conclusion about the Owner's specific test scale is authorized.

**Verified documented pressure conventions (conventional factors):**
- **cmH₂O** = centimetre of water column; 1 cmH₂O = **98.0665 Pa** under the NIST *conventional* definition. Instrument-specific 4 °C water-column scales can have a slightly different factor (e.g. 98.0638 Pa), so name the convention/temperature for high-precision use.
- **cmHg** = centimetre of mercury column; 1 cmHg = **1333.224 Pa** (conventional).
- **kgf/cm²** = kilogram-force per square centimetre; 1 kgf/cm² = **98,066.5 Pa**. Not equivalent to cmH₂O or cmHg, and not itself a liquid-column measurement. Some field gauges abbreviate to kg/cm²; match to the actual equipment legend.
- **inH₂O**, **inHg**, psi, Pa, kPa, bar remain separate available conversion choices with established factors. Both metric and imperial remain mandatory across the converter.

**Evidence:** NIST SP 811 Appendix B.9 (https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9), NIST pressure/gas flow table (https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions), Canadian WIKA Mensor CPA2501 instrument manual (cmH₂O and cmHg scales), and Skilled Trades BC/Thompson Rivers University's manometer reference (water-column pressure with air).

**Actual requirement:** Air pressure expressed by a liquid-column height is valid technical pressure. **Never ask the Owner to identify the fluid merely to recommend both scale options**, but **never presume which scale an actual component test calls for**. Tests from a CMM, calibrated instrument and appropriate reference (gauge/absolute/differential) control real MRO work. This is source-checked research, not a claim that a particular aircraft component uses a particular centimetre scale.

**Status:** 🟢 SOURCE-VERIFIED legitimate units; 🟡 exact Owner test scale unverified; 🟣 converter build, calculator visual freeze and install/release gate unchanged. This supersedes only the overly confident prior interpretation of 'centimetres', not the product breadth decision.

**Jerry / FLYPAPER:** caught unsupported automatic interpretation of user shorthand. **Marusya:** corrected existing record in place, no duplicate home. **Dobby/Gertruda/Bone Smuggler:** candidate rule that technical shorthand must be qualified against actual metrology before codifying, unawarded.
