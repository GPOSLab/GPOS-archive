# GPOS — 1090 MHz ADS-B Receive-Only Ground Station / Antenna Project Workcard
**Date:** 2026-11-01 (Toronto)  
**Authority:** Owner requested a full printable antenna project with steps, diagram, consumables, do/do-not and checkpoints.  
**Proof status:** PROPOSED REFERENCE BUILD ONLY; no antenna, SDR, field measurement, installation, VNA calibration or flight reception was performed in this conversation.  
**Identity/authority:** Additive GPOS Mission Control candidate and learning field map. Not a replacement for another approved antenna design. No existing verified antenna configuration recovered through the current project/library and prior-context search; if later found, reconcile before hardware production.

## Plain meaning
Build a low-cost 1090 MHz, receive-only quarter-wave antenna with one vertical element and four ground radials (initial electrical lengths near 69 mm). Connect with short 50-ohm coax to a suitable USB SDR and ADS-B decoding software. Start **indoors at a window**, not on a roof. Work may be useful for civil aviation observation and learning, but is not air traffic control or a safety-of-flight tool.

## Documents (current exact filenames)
- `GPOS_ADSB_1090_ANTENNA_FULL_PROJECT_2026-11-01.pdf` — full 3-page A4 build guide, diagram, tools/BOM, 8 build steps, software chain, diagnosis, safety, log and primary references.
- `GPOS_ADSB_1090_ANTENNA_FIELD_MAP_1PAGE_2026-11-01.pdf` — compact 1-column A4, 16 unchecked steps.

## Baseline hardware plan — tentative until parts/receiver confirmed
- 1090 MHz quarter-wave (~68.76 mm free-space) vertical copper wire and four similarly sized radials, 90° in azimuth and roughly 45° below horizontal.
- N-female four-hole flange chassis connector with suitable center solder terminal; four ring-terminal radials fastened with M3 screws, nuts, washers; 50-ohm low-loss coax to SDR's actual connector (often SMA female).
- Conductive isolated center vs ground must be checked with a multimeter; proper RF matching unproven absent calibrated VNA/S11 measurements.
- An antenna alone cannot decode/plot aircraft. Need SDR receiver and Windows ADS-B decoder or Raspberry Pi + dump1090-fa, if separately selected and verified.
- First placement indoors / window; no waterproofing or structural claims for any outdoor use.

## HARD HOLDs
- PURPLE: no rooftops/chimneys/masts/outdoor long coax or exterior penetration on this plan, no proximity to utility power lines. Lightning, grounding, bonding and local code require separate professional review.
- PURPLE: no 1090 MHz transmitting, no aircraft modification, no use of incomplete local ADS-B display as a safety-of-flight/ATC service.
- PURPLE: no installing new SDR drivers or software until Owner authorizes a device/OS path; never disable system security to force a driver.
- PURPLE: protected Grandpa older Windows/GPOS D: and separate old laptop with deleted files remain out of scope.
- PURPLE: no parts purchased, local/network feeds shared, recurring software, account/geo upload or new antenna deployment without an exact Owner gate.

## 16-step field map
- [ ] ADSB-01 Inventory the cellar for SDR, connector, 50-ohm coax, tools, copper.
- [ ] ADSB-02 Separate safe bench PC/workspace; protected devices remain untouched.
- [ ] ADSB-03 Indoor/window receive-only baseline and outdoor HOLD.
- [ ] ADSB-04 Confirm exact panel connector mechanical/electrical design.
- [ ] ADSB-05 Cut five copper elements (initially long; exposed final target ~69 mm each).
- [ ] ADSB-06 Bond upright to center, radials to shell, space at 90°.
- [ ] ADSB-07 Bend radials down ~45°, strain-relieve, nonmetal base.
- [ ] ADSB-08 Record continuity PASS/PASS/OPEN with center/shield separated.
- [ ] ADSB-09 Confirm exact SDR receiver hardware and local Windows software compatibility.
- [ ] ADSB-10 Short 50-ohm coax chain, compatible decoder launched.
- [ ] ADSB-11 Record actual decoded message count / airframes for window A.
- [ ] ADSB-12 Controlled comparable window B trial (same settings/time interval).
- [ ] ADSB-13 VNA / filter / gain trial only with measured need and approved hardware.
- [ ] ADSB-14 Receipt with element dimensions, connector, photos, dates, software and performance.
- [ ] ADSB-15 Preserve best working original; candidate changes on separate variant only.
- [ ] ADSB-16 Separate Owner review for outdoor/public-feed/expanded software application.

## Suggested stage receipt format
`DATE | ADSB-ID | state (NOT RUN/WORKING/PASS/FAIL/HOLD) | exact device/part/version | original vs candidate measurements | evidence/photo/hash | reviewer | next action/gate`

## Verified reference basis (public sources)
1. FlightAware antenna/cable/placement: https://www.flightaware.com/adsb/piaware/build/optional
2. FlightAware recommended 50-ohm coax: https://support.flightaware.com/hc/en-us/articles/37946373021463-Cables
3. N-type flange radial construction with measured tuning: https://davy.network/projects/adsb-antenna/
4. Windows RTL1090 setup and driver caveats: https://www.rtl-sdr.com/a-detailed-guide-to-setting-up-rtl1090-for-ads-b-decoding/
5. FlightAware PiAware with dump1090-fa: https://www.flightaware.com/adsb/piaware/install
6. Canadian ADS-B 1090 ES context: https://www.navcanada.ca/en/air-traffic/space-based-ads-b/ads-b-performance-requirements.aspx

## Roles, provenance and handoff
- **Jenny / NDT Guy / Kolobok (technical-method lens):** RF geometry, mechanical checks and honest distinction between theoretical and measured tuning. Actual VNA hardware not available/used.
- **Gertruda / Dobby:** searched earlier GPOS source first; maintain original/prototype provenance and separate safe test samples.
- **Jerry:** disambiguate ANTENNA ≠ SDR ≠ DECODER ≠ AIR TRAFFIC CONTROL; no false claim of verified range.
- **Tom / Spike:** outdoor electrical/structural and transmitting/driver installation permissions remain HOLD.
- **Marusya:** additive proposal, no previous record overwritten; follow stable IDs with evidence.
- **Dobby / Gertruda / Bone Smuggler:** capture only candidate reusable 'theory -> build -> continuity -> actual RF A/B' workflow, no Bone/XP issuance.

## GPOS OPINION / DM OPINION
- **GPOS:** GREEN for researched printable physical plan; YELLOW for unbuilt antenna and SDR software; PURPLE for actual purchase, hardware changes, outdoor mounting and data sharing.
- **DM:** AGREE. Start with the first safe indoor spider antenna and separate SDR reception benchmark before any gain, filters, outdoor work or custom app.

## MARUSYA NEXT
1. Owner inspects actual existing parts (connector, SDR exact model and coax) without modifications; compare to this provisional part list.
2. If/when approved, prepare a bounded physical bench work order and carry the actual results to this existing workcard.
3. Future modifications of a protected original or deployment need separate Owner-specific approval.
