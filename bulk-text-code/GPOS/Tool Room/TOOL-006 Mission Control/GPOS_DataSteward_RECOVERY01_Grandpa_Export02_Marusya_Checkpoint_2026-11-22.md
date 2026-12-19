# Data Steward RECOVERY01 — Grandpa Windows export 02: independent evidence

**Observed:** 2026-11-22. **Existing home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`. **Work card:** Data Steward Windows internal service tool, RECOVERY01 (not lost original P02).

**Verdict: 🟢 PASS_BOUNDED** for this one clean-baseline CSV export on Grandpa, based on actual two owner-uploaded file bytes and independent parser/hash comparison. **🟡 NOT FULL CLIENT ACCEPTANCE** and no claim of uptime/long-run freeze-free operation. C LIGHT 🟣 HOLD/frozen.

## Evidence
- Actual Windows output CSV: `01_baseline_clean_1278_16530_copy.csv`; sha256 `225b62e439c02beefeec446d322bcd2fb1027037c45f6f3fe6d7f04cdb4477fa`.
- Actual Windows JSON report: `01_baseline_clean_1278_16530_report.json`; sha256 `e9be0ab3f10abadf1c24e113b0f4ae3fa074788828b1fd6913ab7050be32414b`.
- Packaged synthetic original: `practice/01_baseline_clean.csv`; sha256 `61c5cde6e5ee8087ee355587d3f40a63fdbb9c633a63a7501a12e9630025a72f`, exactly matches `input_sha256` reported on Grandpa.
- Report `output_sha256` equals independently hashed exported CSV.
- Independently parsed UTF-8-SIG CSV: **3 data records, 6 headers**, all **24 cells (including 6 header cells)** unchanged in value and position; zero reported issues, zero trims, zero formula guards.
- Original file is 163 bytes (UTF-8 BOM + CRLF); output 156 bytes (no BOM + LF). Byte-level serialization differs; **data values do not**. A professional trace ledger should explicitly distinguish serialization from cell-value modifications.
- No independent post-run readback of the on-disk original on Grandpa; matching input SHA in the program report substantiates which original bytes it read.
- `limitations[]` includes *No native Windows device result*, now stale after Owner's real Grandpa audit/export evidence; fix text in a future versioned engineering update, **not** by modifying the protected existing trial kit.

## What remains
1. **Next single useful trial:** drag `practice/13_dirty_pub_orders.csv` onto `START_HERE_WINDOWS.cmd`, choose option **2** (no trim), then return the new `_copy.csv` and `_report.json` to compare issues and any guard transformation. If drag/drop fails, state it; no silent false PASS.
2. Validate option 3 trimming only after option 2, as separately authorized; review exact changed cells.
3. Broader 15–20 varied files, long-run Windows reliability, change ledger, human-friendly client summary and field-quality acceptance remain open.
4. Existing files, executable and frozen C LIGHT design not changed.

**Methods:** Jerry investigated value-vs-byte and stale report semantics; Marusya recorded exact verified evidence. Dobby/Source custody protect original source. No autonomous character/Fairy executable claimed. Bone candidate: distinguish byte-level CSV normalization from business-data cleaning; no Bone or XP awarded.
