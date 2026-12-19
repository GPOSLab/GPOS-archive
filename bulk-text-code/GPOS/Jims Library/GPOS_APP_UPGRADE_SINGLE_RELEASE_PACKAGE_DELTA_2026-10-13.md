# GPOS App Upgrade Control Standard — Single-Release-Package Clarification

**Date:** 2026-10-13  
**Authority:** Owner "GO" after accepting repair + a single user-friendly release package.  
**Relation:** Additive clarification to `/GPOS/Jims Library/GPOS_APP_UPGRADE_CONTROL_STANDARD_CURRENT_2026-10-13.md`; does not replace it or bypass its installation/publisher gates.

## Usability rule for future graphical GPOS Windows EXEs and Android APKs
The normal product release package should, where technically appropriate, be directly recognizable by the application's UPGRADE/CHECK FOR UPDATES control. Do not make the Owner manually assemble a second, unusual update ZIP. Supply a machine-readable, versioned **product-specific update manifest** in the ordinary handoff package. An exception requires explicit documented packaging rationale.

## Safety rule
The app still must verify identity, platform, version ordering, file manifest and actual byte hashes. Publisher authenticity **requires an independent trust root** (authentic signing certificate or authenticated expected digest); self-consistency alone is never proof of publisher. Upgrades and installs require separate authority; older release/LKG/data protection and rollback remain mandatory.

A strict file allowlist + hash-list may cover incidental README/QA materials in a normal release, but must not admit arbitrary executables, ZIP paths, symlinks, renamed payloads or unlisted files. The approved update channel, OS consent and existing worker machinery still govern execution.

## Platform split
- **Windows:** ordinary distribution ZIP + product release manifest, user-initiated review, then a separately qualified installer; Watchtower v0.4.3 is a review/stage-only candidate.
- **Android:** validated APK/signing/applicationId/versionCode, system-approved install/Play Update mechanism. A Windows ZIP verifier is not an APK installer and must not be copied as one.

## Qualification
Test cancellation, same/older/other product, forged/tampered files, arbitrary member/path attacks, successful review/staging of a *genuine newer* release, and post-install/rollback on the real target before claiming complete upgrade functionality. Keep partial capability status honest.
