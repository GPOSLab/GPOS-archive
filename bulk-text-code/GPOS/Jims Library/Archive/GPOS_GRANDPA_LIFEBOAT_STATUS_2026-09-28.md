# GPOS GRANDPA LIFEBOAT — STATUS — 2026-09-28

**Status:** 🟡 CLOUD SIDE ACTIVE / v0.1.2 OFFLINE-QUALIFIED / GRANDPA BOOTSTRAP NOT YET AUTHORIZED OR COMPLETED  
**Authority:** continuity/evidence only; no install or activation authority granted by this record.

## 1. WHY THIS EXISTS

The normal Grandma → Tailscale → Grandpa SSH road failed twice during CHA archaeology with TCP/22 timeout. The first failure was locally repaired by starting Windows `OpenSSH SSH Server (sshd)` and setting it Automatic. The road later failed again.

A recovery mechanism that itself does not depend on SSH is therefore materially useful.

## 2. LIVE CLOUD STATE

Supabase project `GPOS Grandma Relay` currently contains:
- Edge Function `grandpa-lifeboat` — ACTIVE, version 1.
- Tables `lifeboat_devices` and `lifeboat_commands` — present.
- Current table state at this checkpoint: zero registered Lifeboat devices / zero commands.

Therefore the cloud half is deployed, but Grandpa has not completed device bootstrap/registration.

## 3. CANDIDATE STATE

Newest inspected candidate: `GPOS Grandpa Lifeboat v0.1.2`.

Self-contained package evidence:
- embedded candidate ZIP bytes: 14,133
- SHA-256: `8EE3BD0C56CCF0DB289CA7689AF53A42B08007C3739956714982A59622D4129D`
- offline qualification report: 16 / 16 checks GREEN
- manifest and embedded files hash-checked offline during this pass.

## 4. ARCHITECTURE

`ChatGPT -> Supabase recovery queue -> Grandpa Lifeboat (SYSTEM) -> bounded recovery action -> receipt`

Lifeboat is intentionally independent of the normal SSH control road.

Remote allowlist in v0.1.2:
- `STATUS`
- `START_RDC`
- `RESTART_RDC`
- `START_DOWNLOAD_INGRESS`
- `RESTART_DOWNLOAD_INGRESS`
- `START_SSHD`
- `START_TAILSCALE`
- `RESTORE_BRIDGE_LKG`

There is deliberately no generic `RUN_COMMAND`, arbitrary PowerShell, arbitrary executable, arbitrary path write, or remote payload execution.

## 5. EXACT SSH RECOVERY BEHAVIOR

`START_SSHD` calls the bounded service helper for Windows service `sshd`:
- read service state;
- start it only if not already Running;
- refresh state;
- fail if it is still not Running;
- return a bounded service-running receipt.

This directly addresses the recurring failure encountered during CHA archaeology.

## 6. PERSISTENCE / SECURITY

Installer behavior inspected offline:
- requires Administrator once;
- pins the interactive Owner as `...\\Jenny` and HOLDs if unexpected;
- stores the device token only in protected SYSTEM config; durable receipts carry only its SHA-256;
- creates a SYSTEM scheduled task `GPOS Grandpa Lifeboat` with an AtStartup trigger;
- restart policy: up to 10 retries at 1-minute intervals;
- applies explicit ACLs to recovery/project/queue areas;
- pins a known-good Grandpa Bridge by exact SHA-256 before allowing Bridge restore;
- uses a separate limited interactive Jenny helper only for RDC / Download Ingress user-context actions;
- includes an uninstall script.

## 7. OWNER / HARD-GATE STATE

No Lifeboat install or activation was performed in this pass.

The remaining step is a one-time local Grandpa bootstrap of the already-audited v0.1.2 self-contained installer, followed by:
1. device registration using only the token SHA-256;
2. heartbeat + `STATUS` proof;
3. deliberate bounded Bus Test™;
4. independent verification that normal road recovery worked.

This requires explicit Owner approval because it installs persistent recovery machinery, creates scheduled tasks, applies ACLs, and registers a new recovery connection.

## 8. CURRENT VERDICT

**GPOS:** 🟢 architecture fits the recurring failure and preserves bounded recovery.  
**Engineering:** 🟢 `START_SSHD` / `START_TAILSCALE` are the right independent primitives for this control-road failure class.  
**Agreement:** full.  
**Operational status:** 🟡 candidate ready for explicit Owner-approved bootstrap + Bus Test; not yet GREEN in production.
