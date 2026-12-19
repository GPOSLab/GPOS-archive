# GPOS BONE MINING BATCH — MEDIA PLAYER — 2026-09-29

Status: 🟡 STORE-FIRST / FILTER-LATER COLLECTION
Purpose: Preserve plausible reusable value discovered during GPOS Media Player work before the later Cellar comparison/dedupe/appraisal pass. Collection is not promotion.
Found during: GPOS Media Player v0.1 → v0.5 work on Grandma / Samsung Galaxy S20 FE.
Crew lenses: Gertruda provenance, Jerry seams/forgotten connections, Dobby minimal-repair/reuse, Bone Smuggler anti-false-treasure, Reanimator/TOOL007 salvage appraisal.

## MP-BM-001 — libVLC AAR + native-library APK packaging route
- FOUND BY: build work + Jerry/Dobby continuity review.
- MATURITY: 🟡 reusable candidate.
- FINDING: Narrow adapter takes libVLC Android AAR content, exposes classes.jar/local JAR path, packages required assets + arm64 native libraries, then returns through the proven APK Builder signing/verification path.
- EVIDENCE: Repeated successful signed Media Player builds with libVLC payload; v1/v2/v3 signature verification and ARM64 payload checks passed.
- USE / SOCKET: APK Builder / future Android projects requiring AAR + native JNI payloads.
- NOT PROVEN: materially different second Android library/project reuse.
- DISPOSITION: STORE / TEST-LATER / possible MERGE into APK Builder after cross-project proof.

## MP-BM-002 — Android local-media intake + recursive folder queue
- FOUND BY: Owner feature request + player implementation/runtime proof.
- MATURITY: 🟡 reusable candidate.
- FINDING: Multiple ACTION_OPEN_DOCUMENT audio selection + ACTION_OPEN_DOCUMENT_TREE recursive audio discovery + persistent URI permission + duplicate suppression + queue/autostart behavior.
- EVIDENCE: Owner loaded a folder containing 66 tracks; queue rendered and first track autostarted successfully.
- USE / SOCKET: future audio tools, BPM Counter, media inspection/player utilities.
- NOT PROVEN: reuse outside GPOS Media Player.
- DISPOSITION: STORE / FILTER LATER.

## MP-BM-003 — bounded Android Test Finger pattern
- FOUND BY: Test Finger project spawned from Media Player regression needs.
- MATURITY: 🟡 candidate / bounded mechanical proof strong; remote loop incomplete.
- FINDING: Accessibility test tool hard-whitelisted to a GPOS-owned package, known resource IDs, bounded button actions and slider gestures, no arbitrary package/coordinate command API.
- EVIDENCE: Mechanical smoke action engine passed; remote polling proven; full remote start→result loop still HOLD.
- USE / SOCKET: mechanical regression testing for future GPOS-owned Android applications.
- NOT PROVEN: safe reusable multi-app packaging and fully remote result loop.
- DISPOSITION: STORE / TEST-LATER / do not promote yet.

## MP-BM-004 — old-D8 compatibility detector opportunity
- FOUND BY: Jerry from repeated failures in Media Player and Test Finger.
- MATURITY: 🟡 failure-boundary candidate.
- FINDING: Old D8 toolchain repeatedly failed on compiler-generated anonymous/bridge/synthetic class patterns; lambda/method-reference/interface simplification repaired builds without changing APK Builder core.
- EVIDENCE: Same failure family appeared in materially separate Media Player/Test Finger source paths and was repaired successfully.
- USE / SOCKET: APK Builder preflight / compatibility warning / source-shape lint before D8.
- NOT PROVEN: reliable automatic detection rule and breadth across other projects.
- DISPOSITION: STORE / appraise for APK Builder MERGE.

## MP-BM-005 — libVLC EQ wrapper + vertical hardware control module
- FOUND BY: Owner EQ request + Reanimator reuse lens.
- MATURITY: 🟡 candidate / build-proven, runtime audio proof pending.
- FINDING: PlaybackController wrapper exposes libVLC EQ enable/bypass, preamp, bands, presets and reset; separate controller drives compact vertical hardware-style sliders.
- EVIDENCE: v0.4/v0.5 source compiled and packaged successfully.
- USE / SOCKET: future Android audio applications, player family, BPM/audio workshop tools.
- NOT PROVEN: Owner audible EQ behavior / cross-project reuse.
- DISPOSITION: STORE / TEST-LATER.

## MP-BM-006 — playback-state-linked retro activity meter
- FOUND BY: Owner visualizer request + Bone Smuggler truth boundary.
- MATURITY: 🟡 UI candidate.
- FINDING: Lightweight custom view animates segmented retro bars only while player status is PLAYING and freezes otherwise; intentionally described as activity meter, not measured spectrum.
- EVIDENCE: v0.5 build and source-marker verification passed; phone runtime proof pending.
- USE / SOCKET: low-cost retro activity indicator for player skins/widgets/desktop shell.
- NOT PROVEN: runtime visual quality; not audio-reactive spectrum analysis.
- DISPOSITION: STORE / PARK true-spectrum claim until real audio-tap proof.

## Cellar-later questions
- Does MP-BM-001 belong inside APK Builder rather than as separate Gear?
- Does MP-BM-004 merge with existing APK Builder diagnostics/compatibility machinery?
- Can MP-BM-002 become a shared Media Intake organ with BPM Counter?
- Does Test Finger become general bounded Android QA Gear after second-app proof?
- Do EQ + activity meter + future skin contract form one Audio UI Skeleton or remain project-local?

Collection != promotion. Preserve now; compare/dedupe/appraise later.
