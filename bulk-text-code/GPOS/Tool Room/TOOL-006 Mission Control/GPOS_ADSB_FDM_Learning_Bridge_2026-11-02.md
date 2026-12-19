# GPOS — ADS-B × Flight Data Analysis: Existing-project learning bridge
Date: 2026-11-02 (Toronto); Owner instruction: "We need to combine that with adsb" following flight-data-analyst career exploration.

## Decision / plain meaning
Use the EXISTING receive-only ADS-B 1090 MHz antenna workcard as an eventual real-world data source for learning flight trajectory/event analysis. This is an additive learning relationship under existing GPOS Mission Control, NOT a new application, antenna build, job qualification, deployment, program acceptance or new department.

## Source continuity
- Existing antenna source: `/GPOS/Tool Room/TOOL-006 Mission Control/GPOS_ADSB_1090_ANTENNA_PROJECT_WORKCARD_2026-11-01.md` (unbuilt proposal), companion three-page and one-page PDFs.
- Career source: `/GPOS/Tool Room/TOOL-006 Mission Control/GPOS_2027_Aviation_Analysis_Job_Hunting_Sources_2026-11-02.md`; user's primary interest is interpreting flight events, NOT developing flight recorder software.
- Owner priorities unchanged: NDT Lesson 1A/recognized course route and possible workplace mentorship; Windows Media Player revival as primary build; R&R bounded parallel track; Download Manager after player. ADS-B study is optional, not newly active production work.

## Important hard distinction
ADS-B OUT broadcasts surveillance reports (where/when/how high/which direction/how fast over ground, identification, some emergency/status fields), not onboard Flight Data Recorder/QAR data such as hydraulic pressure, actual control inputs, engine telemetry or cockpit audio. A detected climb/turn cannot establish accident cause or equipment failure. Receiver coverage, dropout, latency, barometric versus geometric altitude, calculated derivatives and incomplete airframes require confidence/limitations in any report. Reception data is not an ATC/safety-of-flight service.

## Bounded three-gate learning sequence
A — NO HARDWARE / NO COST: import an authorized public OpenSky aircraft track or prepared dataset into a spreadsheet/CSV viewer on Windows. Inspect timestamp UTC, aircraft ID/callsign (when present), latitude/longitude, barometric altitude, ground speed, track and vertical rate (when available). Graph altitude/speed over time, write observation-versus-hypothesis report. No manual phone work required.
B — ORIGINAL ANTENNA HARDWARE, SEPARATELY OWNER-APPROVED: inventory SDR/connector/coax, follow existing 1090 MHz quarter-wave indoor receive-only workcard, decode locally, log 15–30 minutes, preserve raw data + parser version + timestamp and source. No rooftop/long outdoor coax, no transmitter, no public feed sharing.
C — SAME REPORT ON OWN DATA: inspect flight sequence from receiver; note missing frames and local reception limitations. Compare with a public, authorized FDR dataset as a separate educational exercise, explicitly distinguish sources and accessible fields. Do not merge sources into false evidence of an aircraft problem.

## Candidate fields / acceptance
CSV or JSON: source_id, timestamp_utc, icao24, callsign if provided, lat, lon, baro_altitude_m, geo_altitude_m if available, ground_speed_m_s, vertical_rate_m_s if available, track_deg, receiver_or_API_provenance, parser_version, missing_fields, data_quality_flags, original_sha256. Fields unavailable in source remain null, not invented.
First learning proof: one 10–20 minute permitted track, 2–3 charts (altitude, ground speed, vertical rate when present), one evidence-limited written report: `OBSERVED / UNKNOWN / HYPOTHESES / NEXT EVIDENCE`, exact source+UTC and no causal claim. This does NOT qualify the Owner as FDM analyst.

## External sources checked on Nov 2 2026
- FAA ADS-B in/out basics: https://www.faa.gov/air_traffic/technology/equipadsb/capabilities/ins_outs
- Australian CASA fields and rates: https://www.casa.gov.au/operations-safety-and-travel/airspace/automatic-dependent-surveillance-broadcast-ads-b/how-ads-b-works
- OpenSky publicly available datasets: https://opensky-network.org/data/
- OpenSky API limitations, current credits, own-feed rules: https://github.com/openskynetwork/opensky-api/blob/master/docs/free/rest.rst
- OpenSky licensing/terms: https://opensky-network.org/about/faq
- FlightAware local decoder ports: https://support.flightaware.com/hc/en-us/articles/37944925213975-Streaming-Data-from-your-ADS-B-Receiver
OpenSky data use permitted for personal/non-profit subject to terms; commercial use requires consent. Do not automate API scraping, require login/purchase, or use protected data without Owner authorization.

## Crew method effects (review only; NOT autonomous tools)
- Jenny/Mario: reused original antenna/source pipeline without creating replacement engine.
- NDT Guy: separates surveillance observations from inference and FDR equipment measurements.
- Jerry: prevents 'ADS-B = black box' terminology error and extra work on failing phone.
- Gertruda/Dobby: raw-file provenance, source/version/hash and protected original copies.
- Tom: receive-only, no publication/home receiver geolocation, protected drives.
- Marusya: additive continuation, existing priorities intact, no current source overwritten.
- Bone Watch: candidate cross-domain workflow `source data -> quality/caveat -> timeline -> cautious inference -> independent source check`, appraisal only, no Bone/XP.

## Status
GREEN: existing antenna reference and valid external educational data sources; YELLOW: learning bridge proposed, no selected specimen/analysis; PURPLE: hardware purchase/build/device installation/API automation/antenna deployment/public feed untouched. NEXT: when Owner chooses, do one no-hardware sample track analysis before any SDR purchase. No course registration, job application or new GPOS software build occurred.
