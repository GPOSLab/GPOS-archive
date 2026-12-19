# GPOS GRANDPA LIFEBOAT v0.1.3 — CANDIDATE

**v0.1.3 correction:** the token generator now uses `RandomNumberGenerator.Create().GetBytes(...)`, which is compatible with Windows PowerShell 5.1 / .NET Framework on Grandpa.


Correction: fixes PowerShell owner-variable parsing in the ACL step, pins the active interactive Jenny session instead of the elevated process environment, and checks ACL command exit codes.

Goal: eliminate the "Owner is on a bus and Grandpa has no hands" single-point failure.

## Architecture
`ChatGPT -> Supabase recovery queue -> Grandpa Lifeboat (SYSTEM) -> bounded recovery action -> receipt`

A second **Jenny Recovery Helper** is registered once during bootstrap. The SYSTEM Lifeboat can demand-run that helper in the already logged-in Jenny session for the two user-context components that cannot safely be started as SYSTEM: RDC and GPOS Download Ingress.

## Remote allowlist
- `STATUS`
- `START_RDC`
- `RESTART_RDC`
- `START_DOWNLOAD_INGRESS`
- `RESTART_DOWNLOAD_INGRESS`
- `START_SSHD`
- `START_TAILSCALE`
- `RESTORE_BRIDGE_LKG`

There is deliberately no `RUN_COMMAND`, arbitrary PowerShell, arbitrary executable, arbitrary path write, or remote payload execution.

## Bridge safety
The installer does **not** assume the live Bridge is healthy. It searches the existing Grandpa Gate directory for the exact known-good SHA-256 supplied to the installer, copies only that matching file into the Lifeboat LKG shelf, and pins the hash. For the current environment, the default known-good hash is the previously verified v1.8 hash:
`04C4A4FC6631714C5EAF57EA68B5483C61ADE40F7C60F43B015B3D498FBF7C7F`.

`RESTORE_BRIDGE_LKG` backs up the current gate, stages the LKG copy, verifies the hash before and after replacement, then locally runs `GPOS_VERSION`. Failure returns a failed receipt; there is no fallback shell.

## One-time home bootstrap
1. Deploy the candidate Supabase schema and Edge Function after explicit Owner approval.
2. Run `INSTALL_GRANDPA_LIFEBOAT_v0.1.3.ps1` elevated on Grandpa with the deployed Edge Function URL.
3. Installer creates both scheduled tasks, generates a device token, stores it only in the protected SYSTEM config, prints/stores only its SHA-256 in the install receipt, finds the exact LKG Bridge by hash, pins RDC/Ingress worker hashes if present, and runs a real demand-start self-test of the Jenny helper.
4. Register `device_id + device_token_sha256` in Supabase.
5. Verify heartbeat and `STATUS`.
6. Deliberately break one normal road and recover it remotely. Owner touches nothing. This is the **Bus Test™**.

## Bus Test™ acceptance
Grandpa is powered and online. Owner does not touch it after setup. A normal control road is intentionally stopped or broken. ChatGPT queues only an allowlisted recovery action. Lifeboat claims it, performs the pinned recovery, returns a receipt, and the normal road is independently reverified.

Only after that is Grandpa Lifeboat GREEN.
