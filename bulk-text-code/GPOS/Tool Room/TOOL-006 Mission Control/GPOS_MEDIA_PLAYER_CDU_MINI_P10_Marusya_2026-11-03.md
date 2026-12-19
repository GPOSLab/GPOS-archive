# Marusya — P10 CDU Mini Modular checkpoint — 2026-11-03

- **Owner scope:** preserve current P09 compact/warm CRT/thin font; remove extra waveform; refine slender spectrum/EQ/volume/seek; split playlist and EQ into real, independently openable/minimizable (shade)/closable browser-module windows; no mobile rebuild.
- **Protected reference:** P09 SHA256 `acee96b846ce8049333f1450b1f0fc9eaaa79eb9525e3ebab7346194e57445c3` and source file copied without modification.
- **Candidate:** P10 SHA256 `f0d0fe4c61300eab72b9e7dfc0e35149f6af1285c611f15eb89580f1a7215ddf`. Single-file offline self-contained HTML.
- **Source proof:** 10/10 checks PASS; three original embedded PNG steel textures and audio tag exactly retained; original audio JS matches except two cosmetic spectrum width/glow modifications.
- **Chromium QA:** 33/33 checks PASS in browser environment (not Windows field); playlist popout open/shade 260→115/restore/close/reopen; EQ popout and controls; generated local WAV loaded; popup denial fallback.
- **Correct language:** "SHADE" collapses module window to header; it is not identical to OS taskbar minimize. Browser native window minimize may be used through titlebar where present. `--app` Windows 10 launcher and local-file behavior NOT actually field tested.
- **Proof boundary:** no native Windows EXE, signing, public deployment, commercial name clearance, Owner visual gate; all on HOLD.
- **Current project route:** file P10 TEST and engineering evidence in existing Production Department / Field Tests. Checkpoint in existing TOOL-006 Mission Control. Earlier B.2/P03/P04/P08/P09 preserved. No prior release superseded without Owner acceptance.
- **Next:** Owner tests on Grandpa: LIST→SHADE→LIST restore→×→LIST reopen while audio continues; EQ similarly; if issue, capture screenshot/browser and repair this candidate. Avoid scope drift.
- **BONE WATCH:** shade/reopen under popup-blocked browser is reusable QA contract; candidate only, no Bone/XP.
