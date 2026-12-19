# GPOS GRANDPA LIFEBOAT — BUS TEST — 2026-09-29

**Status:** 🟡 LIFEBOAT GREEN / TAILNET RECOVERY INCOMPLETE
**Scope:** Grandpa recovery path; no RDC; no generic shell.

## Live Bus Test receipts
- Bootstrap STATUS completed GREEN on `grandpa-desktop-erc405g`.
- Installed agent reports version `0.1.3`, running as `NT AUTHORITY\\SYSTEM` on `DESKTOP-ERC405G`.
- `START_SSHD` command `b0130000-0000-4000-8000-000000000101` completed `done` with `SERVICE_RUNNING:sshd`.
- `START_TAILSCALE` command `b0130000-0000-4000-8000-000000000102` completed `done` with `SERVICE_RUNNING:Tailscale`.
- Post-recovery STATUS command `b0130000-0000-4000-8000-000000000103` completed `done`; reports `sshd=Running`, `tailscale=Running`, `bridge_lkg_hash_ok=true`, Jenny recovery helper `Ready`.

## Independent verification
- Normal Grandma -> SSH -> Grandpa Bridge `GPOS_VERSION` attempt after recovery still failed with exit 255.
- Fresh Grandma-side Road Doctor after `START_TAILSCALE`:
  - ping `100.86.40.101`: 2 sent, 0 received, 100% loss.
  - `8787/health`: timeout.
  - `8788/health`: timeout.

## Finding
Lifeboat v0.1.3 itself is operational and can execute bounded SYSTEM recovery commands over its independent public recovery channel.

However, `START_TAILSCALE` currently proves only that the Windows Tailscale service is in the `Running` state. It does **not** prove tailnet connectivity or recover a wedged/disconnected Tailscale tunnel. Therefore:

`SERVICE_RUNNING:Tailscale` != `TAILNET_REACHABLE`

## Missing recovery organ
Candidate vNext Lifeboat capability:
- bounded `TAILSCALE_STATUS` / tailnet reachability check;
- bounded `RESTART_TAILSCALE` with post-restart connectivity proof;
- keep no generic shell / arbitrary command execution.

A wake/power-continuity lane may also be worth qualifying later, but the current Bus Test does not require assuming sleep because Lifeboat continued heartbeating and executing commands while the tailnet remained unreachable.

## Current traffic lights
- Lifeboat registration: 🟢
- Lifeboat heartbeat / command queue: 🟢
- START_SSHD: 🟢
- START_TAILSCALE service-state action: 🟢
- Grandpa Bridge LKG hash: 🟢
- Tailnet reachability from Grandma: 🔴
- Normal SSH bridge road: 🔴
- CHA destructive surgery: 🟠 still gated by verified backup

No new authority granted by this record.
