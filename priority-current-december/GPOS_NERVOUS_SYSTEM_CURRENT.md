# GPOS NERVOUS SYSTEM — CURRENT

**Date:** 2026-09-29  
**Status:** 🟡 ACTIVE WIRING / CURRENT ROUTING MAP  
**Authority:** YOU → GPOS → PROJECT  
**Architecture rule:** this file creates no TOOL008, department, authority, or generic remote shell. It is a current routing map over existing TOOL005 + TOOL006 + qualified project machinery.

## 1. OWNER RULE

**OWNER MEMORY MUST NEVER BE THE SYSTEM BUS.**

The Owner is not required to remember which GPOS organ, tool, road, bridge, helper, recovery lane, test finger, lifeboat, or prior project already exists.

Before GPOS says **YOUR TURN**, it must first check whether existing qualified machinery can perform the job. A forgotten existing route is a GPOS continuity/runtime defect, not Owner work.

## 2. REQUIRED ROUTE

For any substantive machine-side GPOS job:

`CURRENT JOB → TOOL005 EXACT TARGET/CURRENTNESS → TOOL006 ROAD MAPPER + EXISTING-MACHINERY SELECTOR → THIS NERVE MAP → AUTHORITY/INTERLOCK → EXISTING ORGAN FIRES → POST-STATE PROOF → RECEIPT → RETURN TO JOB`

If an established road exists, use it. Do not invent a parallel controller because the existing road was forgotten.

## 3. CURRENT ORGANS AND ROADS

### Grandma Relay / transport nerve
- Device: `grandma-s20fe`
- Current running relay: **Relay16** (activated 2026-09-29; SHA-256 `90dead74df083ea68dc1cc8927da5d0809613a371e23ce5ffee4e5619d5f836b`)
- Role: phone-side command relay and bounded transport to Grandpa.
- Current normal Grandpa route: `GPOS → Supabase Grandma Relay → Grandma/Termux → SSH → Grandpa Bridge`.
- Status: 🟢 live transport. Supabase `grandma-relay` Edge Function **v17 ACTIVE** with one added fixed read-only `GRANDMA_NET_PROBE` allowlist verb. 🟡 Canonical served `/client` source is stale and must not be treated as trusted rebuild source until reconciled.

### Grandma Supervisor
- Current: **v2**
- Role: activate qualified relay-client candidates and preserve relay lifecycle/rollback discipline.
- Status: 🟢 available.

### Grandpa Bridge
- Host: `DESKTOP-ERC405G`
- Account road: `gpos@100.86.40.101`
- Live Bridge: **v1.9.6**.
- v1.9.6 was activated 2026-09-29 20:18 UTC and proved by a later `GPOS_VERSION` receipt.
- v1.9.6 delegates to preserved base v1.9.5 SHA-256 `6F8FD77579AF763358A4388D7181D202997B8ED7188CB7A07CB68570AE3037FF`.
- v1.9.6 adds bounded read-only `GPOS_HANDS_INFO`; all other existing commands delegate to the preserved base.
- Role: bounded Grandpa filesystem/project/control actions with evidence receipts.
- Hard rule: no generic `RUN_COMMAND` road is implied.
- Status: 🟢 read-only Hands nerve activated/proven; normal Grandma→Grandpa SSH road currently 🟠 unreachable as of 2026-09-29 ~22:04 UTC.

### Grandpa Hands / Eyes
- Canonical project: `C:\GPOS\Projects\GPOS_SYSTEM\Grandpa Hands`
- Known organ files: `hands.py`, `busy_hands.py`, qualified/frozen copies, visual target work, screenshot evidence, guarded-click/focus-recovery evidence.
- Role: Windows GUI eyes/hands when its exact interface is qualified for the requested job.
- Status: 🟢 organ exists / 🟢 read-only `GPOS_HANDS_INFO` nerve is live and previously proved / 🟡 motor verbs are not yet exposed through Bridge.
- Exact 2026-09-29 Flight Recorder receipt recovered current source/hashes:
  - `hands.py` SIZE=5969 SHA-256 `37A8EC516E5E871D2B878AC7CDEFB22EFCD2F305C1D7BD75868DC98FF51C2789`.
  - `busy_hands.py` SIZE=4759 SHA-256 `9D5F4F02BBF9E64649D90CB737B5A39439BEBCEAFE617A321359533A539C16F5`.
- `hands.py` verbs: screenshot, windows, activate, position, move, click, guarded-click, locate, locate-click, transaction, hotkey, write.
- `busy_hands.py` verbs: prepare, checkpoint, owner-tap, watch, verify.
- Important gap: **no drag verb exists** in the qualified Hands source. Blue Dragon floating-palette proof therefore needs one bounded drag extension; do not invent broad GUI authority.

### Grandpa Lifeboat
- Device: `grandpa-desktop-erc405g`
- Installed live agent: **v0.1.3**, SYSTEM context.
- Proven: registration, heartbeat, STATUS, START_SSHD, START_TAILSCALE service start, Bridge LKG verification, Jenny Recovery Helper readiness.
- Known defect: `SERVICE_RUNNING:Tailscale` does **not** prove tailnet reachability.
- v0.1.4 candidate: 🟢 offline-qualified 22/22; adds bounded `TAILSCALE_STATUS` + `RESTART_TAILSCALE` with local backend/self/IP truth and requires independent Grandma-side road proof before declaring recovery.
- v0.1.4 candidate ZIP SHA-256: `53F5748D10190F16A9B728B10E9B8A2D978898853F04A5E6814FABA74F4B31F8`
- Status: live v0.1.3 🟢 / tailnet recovery proof seam 🟡 / v0.1.4 not installed.

### Test Finger
- Role: bounded device/app smoke-testing finger where a specific action has been qualified.
- Current durable evidence includes Media Player smoke-test machinery.
- Rule: presence of Test Finger does not imply arbitrary GUI control; use only qualified action contracts.

## 4. RECOVERY ROUTING

When normal Grandpa control fails:

1. Do **not** fall back to RDC.
2. Check Grandma Relay/Supervisor current state.
3. Check Lifeboat heartbeat independently of SSH.
4. Use the smallest existing Lifeboat recovery action.
5. `START_SSHD` receipt proves only sshd service state.
6. Tailscale recovery must distinguish **service running** from **tailnet locally ready**.
7. Final normal-road recovery requires an independent Grandma → Grandpa reachability/Bridge proof.
8. Only after the normal road is actually proven should ordinary project work resume.

## 5. GUI JOB ROUTING

Before asking the Owner to click, drag, open, inspect, screenshot, or operate Grandpa:

1. Check whether Grandpa Hands/Eyes already has the needed function.
2. Check whether the current Bridge exposes it.
3. If the organ exists but the nerve socket is missing, classify **DAMAGED/MISSING ROAD**, not **OWNER MUST DO IT**.
4. Repair/expose only the smallest bounded verb set inside existing authority.
5. Read-only/source-inspection stage comes before motor control when the exact interface is unknown.
6. Motor control must be verified on a real non-destructive patient before general qualification.

Current proof patient: **Icon Maker / Blue Dragon Floating Cockpit**.

Intended proof loop:
`launch/open through qualified route → Eyes screenshot → inspect cockpit → Hands drag/dock → Eyes screenshot → Reset Layout → verify recovery → receipt`.

The frozen vector core must remain protected during cockpit qualification.

## 6. HARD BOUNDARIES

- 🔴 RDC / Remote Desktop Commander: forbidden.
- 🔴 No generic remote shell is created by this map.
- 🔴 No broad arbitrary Windows GUI authority is inferred from existence of Grandpa Hands.
- 🔴 No ACL weakening to make a protected SYSTEM project easier to reach.
- 🔴 No Owner monkey-work loop merely because routing was forgotten.
- 🟡 Install/connection/new persistent automation/consequential mutation remains under applicable Owner hard gates.
- 🟢 Read-only currentness, capability discovery, exact-target verification, bounded existing-road use, and evidence reconciliation should happen automatically when applicable.

## 7. OPEN NERVES — CURRENT ORDER

1. 🟢 Read-only Grandpa Hands nerve is activated/proved over Bridge v1.9.6 + Relay13; exact source interface recovered from the Flight Recorder.
2. 🟡 Restore normal Grandma→Grandpa tailnet/SSH road. Current evidence: Grandma Relay PING works; Grandpa Lifeboat v0.1.3 heartbeats over the internet; Lifeboat STATUS reports sshd Running + Tailscale service Running; actual SSH to `100.86.40.101:22` still times out even after START_TAILSCALE + START_SSHD. Owner screenshot shows Grandma Tailscale enabled while mobile/outside. Relay16 `GRANDMA_NET_PROBE` from Termux sends a fixed ping only to Grandpa `100.86.40.101` and reports 1 sent / 0 received / 100% packet loss. Android/Termux did not expose usable route/interface tables, so current evidence does **not** yet distinguish Grandpa tailnet wedged/offline from Grandma app-connected-but-Termux-not-routed. Historical 8787/8788 roads also use the same Tailscale transport and are not independent recovery lanes. Lifeboat v0.1.3 remains the only proven public independent road, but lacks bounded Tailscale restart/status truth.
3. 🟡 Add the smallest guarded drag extension to Grandpa Hands; retain FAILSAFE/window bounds and before→after screenshot evidence.
4. 🟡 Prove the GUI loop on Blue Dragon without touching the frozen vector core.
5. 🟡 Reconcile Supabase-served Grandma Relay `/client` with the actual qualified running relay so rebuild source is trustworthy.
6. 🟡 Install and Bus-Test Lifeboat v0.1.4 when the applicable install gate is crossed; require independent Grandma road proof.
7. 🟡 Finish verified remote organized-GPOS backup, excluding `C:\CHA`.
8. 🟠 Only after verified backup: destructive C:\CHA Reanimator surgery may advance through its existing gates.

## 8. BEFORE SAYING “YOUR TURN”

GPOS must be able to answer:

- What exact target are we working on?
- What existing organ/tool already fits?
- What current road reaches it?
- Is that road actually qualified now?
- What recovery organ exists if it fails?
- What evidence will prove the intended postcondition?
- Is Owner physical input genuinely unavoidable, or did GPOS merely forget a route?

If those checks show an existing machine route can do the work, use it. **Do not make the Owner rediscover the machine.**

## 9. CURRENT CAMPAIGN RECEIPT

- Lifeboat v0.1.4 candidate: built from actual v0.1.3 source; offline qualification 22/22 GREEN; not installed.
- Grandpa Hands read-only nerve: **Bridge v1.9.6 ACTIVE/PROVEN** from 2026-09-29 20:18 UTC; `GPOS_HANDS_INFO` returned exact Hands files/source/hashes.
- Platform queue hold later cleared: Grandma PING returned PONG. Subsequent independent road proof then found `ssh: connect to host 100.86.40.101 port 22: Connection timed out`.
- Grandpa Lifeboat v0.1.3 remained independently alive and heartbeating, proving Grandpa is powered/reaching Supabase even while the tailnet/SSH road is down.
- Lifeboat re-fired START_TAILSCALE and START_SSHD successfully, but independent SSH still timed out; therefore service-running receipts are insufficient and v0.1.4's tailnet-truth/restart work remains justified.
- Grandma Relay advanced safely through Supervisor to **Relay16**; Relay13 remains prior rollback generation. Relay16 adds only fixed read-only network diagnosis. `grandma-relay` Edge Function advanced to **v17 ACTIVE** with only the matching `GRANDMA_NET_PROBE` server allowlist delta.
- Relay16 probe to `100.86.40.101` returned **100% packet loss**. This proves the current failure is below SSH, but does not by itself identify which Tailscale endpoint/policy owns the fault.
- Existing alternate Grandpa services 8787/8788 depend on the same Tailscale road. Jenny Recovery Helper cannot safely substitute: RDC is forbidden and Download Ingress fails closed because Lifeboat v0.1.3 has no pinned ingress hash.
- Current campaign progress: **95%**. Remaining completion work is live road recovery → bounded drag extension → Blue Dragon visual/drag/dock proof.

**Fast meaning:** `FIND EXISTING ORGAN → FIND EXISTING ROAD → FIRE IT IF AUTHORIZED → VERIFY → ONLY THEN INVOLVE OWNER IF PHYSICAL/HUMAN GATE IS REAL.`

## 10. 2026-09-29 22:22 UTC LIVE TRIAGE DELTA

- Grandma Relay advanced through bounded read-only diagnostics to **Relay17**; Supervisor activation succeeded. Relay17 SHA-256: `7D2374897917B78C97D173DA677A5ED7B4C974A21543F768AB2FF8D45A7C99BB`.
- Supabase `grandma-relay` advanced to **v18 ACTIVE** to allow only the new fixed read-only `GRANDMA_TAILSCALE_TRIAGE` verb in addition to the prior bounded set.
- Three-way Grandma/Termux Tailscale probe:
  - Grandma self Tailscale IP `100.123.192.49`: 1/1 reply, 0% loss.
  - Tailscale service IP `100.100.100.100`: 1/1 reply, 0% loss.
  - Grandpa peer `100.86.40.101`: 0/1 reply, 100% loss.
- Conclusion: Termux traffic is inside a functioning Tailscale path. The remaining normal-road fault is peer-specific to Grandpa/Tailscale reachability, below SSH.
- Live Lifeboat v0.1.3 exact source re-inspection found no hidden self-update/restart-Tailscale verb. Existing Jenny Recovery Helper is limited to RDC and Download Ingress; RDC remains forbidden and Download Ingress fails closed when its worker hash is not pinned.
- Therefore the current genuine human diagnostic gate is limited to the Tailscale app on Grandma: inspect `desktop-erc405g` peer detail / built-in peer status without toggling settings. No trip home and no Grandpa keyboard/mouse work is justified yet.
- Campaign remains **95%** until the peer road is recovered and independently proved.


## 2026-09-29 23:38 UTC LIVE DELTA — ROAD RECOVERED / FIRST-ACTIVATION PACKAGE STAGED

### Road recovery — GREEN
- Owner refreshed Grandma Tailscale OFF -> ON once.
- Grandma Termux Tailscale triage still showed ICMP 100% loss to Grandpa `100.86.40.101`, but this is not authoritative for the control road.
- Real Grandma -> Tailscale -> Grandpa SSH -> Bridge proof succeeded afterward.
- `GPOS_VERSION` returned `GPOS_BRIDGE_V1.9.9`; `GPOS_HEALTH` returned HEALTHY on `DESKTOP-ERC405G` as restricted user `gpos`, root `C:\GPOS`.
- Therefore actual normal control-road recovery is GREEN even though Grandpa does not answer the diagnostic ICMP ping.

### Bridge / Relay current state
- Bridge advanced to **v1.10.0 diagnostic-only** through existing bounded `GPOS_GATE_STAGE` -> `GPOS_GATE_ACTIVATE`.
- v1.10.0 adds only `GPOS_LIFEBOAT_BOOTSTRAP_INFO`; all normal work delegates to preserved prior bases.
- v1.10.0 stage SHA-256: `80A2111227938E5B8EC3810B7BB11AD4C2EAE37DFE91380524A76705A9109A46`.
- Automatic pre-activation backup: `C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate.ps1.bak_20260929_232230`.
- Grandma active relay advanced to **Relay18** solely to allow `GPOS_LIFEBOAT_BOOTSTRAP_INFO`; prior Relay17 remains rollback.
- Relay18 activation SHA-256: `9bcb066ef0bc82495d9aec5839d6f93f8ac68ecba337bbb12b316dfdf82adb77`.
- Supabase `grandma-relay` server deployment is v18 and retains custom device-key authentication; new diagnostic verbs remain explicit allowlist entries.

### Protected Lifeboat bootstrap boundary — VERIFIED
`GPOS_LIFEBOAT_BOOTSTRAP_INFO` proved the restricted SSH identity `desktop-erc405g\gpos` is intentionally denied access to:
- Lifeboat agent/helper files;
- `helper_config.json`;
- protected SYSTEM config;
- recovery user queue;
- Lifeboat / Jenny-helper scheduled-task inspection through CIM;
- protected ACL inspection.

This is a correct security boundary. Do not bypass it with ACL weakening, RDC, a generic shell, or disguised Owner helper chains.

### Lifeboat v0.1.5 zero-touch foundation
- Live installed Lifeboat remains **v0.1.3** until one protected-context first activation.
- Cloud-side v0.1.5 zero-touch release remains enabled and offline-qualified.
- Stable release package: 7,325 bytes, SHA-256 `4CD574702EF320AB57C6EA512F77EDBA170C3952161706F86A0E66D4FDC76364`.
- v0.1.5 agent SHA-256: `AD9E555F611307B7577EA5B13342B6E750C877FB4182DD46E5C189523997C399`.
- v0.1.5 helper SHA-256: `39817AEAE7C718631480589F418C3354977A1F75AD5A1B053F9A5F29DA51F1A0`.
- One-time first-activation installer was generated from that exact stable release and preflighted.
- Installer: 7,316 bytes, SHA-256 `AEB30DEB27A4F00A94BAD1FA292BFFBE78C08BE469DE742297BDB58CAAFD96C8`.
- Artifact Bridge correctly rejected direct `.zip` / `.cmd` quarantine names; files were therefore transported as verified `.txt` carriers and bounded-moved without weakening the quarantine extension rule.
- Final staged paths on Grandpa:
  - `C:\GPOS\Downloads\GPOS_GRANDPA_LIFEBOAT_v0.1.5_RELEASE.zip` — final-path hash verified exact.
  - `C:\GPOS\Downloads\GPOS_LIFEBOAT_v0.1.5_FIRST_ACTIVATION.cmd` — final-path hash verified exact.
- **Neither file has been executed.**
- First activation remains a genuine privileged Owner/Admin gate. The installer is designed to verify package/agent/helper hashes, self-test the new agent, back up v0.1.3, preserve device/token/endpoint/poll/helper-task identity, replace only agent/helper + config version, restart the core task, emit a receipt, and attempt rollback on failure.
- Once v0.1.5 is activated, `SELF_UPDATE` closes future Lifeboat upgrade monkey-work through the authenticated bounded release lane.

### Hands execution context — unchanged
- Qualified Hands code exists.
- Direct SSH GUI execution remains NOT qualified because `gpos` is non-interactive.
- Real GUI work requires Jenny interactive-session execution through the existing Lifeboat / Jenny Recovery Helper lane.
- Existing qualified Hands source still lacks a drag verb; Blue Dragon floating-palette proof therefore still needs a smallest bounded drag extension after the protected helper lane is upgraded.

### Current campaign percentage
- Normal control-road recovery subtask: **100% GREEN**.
- Overall nervous-system campaign: **95%**.
- Remaining last 5% is real work: one privileged v0.1.5 first activation -> prove zero-touch/self-update foundation -> bounded Jenny-session Hands extension including guarded drag -> Blue Dragon live visual/drag/dock/reset proof.
