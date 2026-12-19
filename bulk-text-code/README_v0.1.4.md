# GPOS GRANDPA LIFEBOAT v0.1.4 — TAILNET RECOVERY CANDIDATE

Purpose: close the automation defect exposed by the 2026-09-29 Bus Test:
`SERVICE_RUNNING:Tailscale` is not proof that the tailnet is online.

New bounded actions:
- TAILSCALE_STATUS
- RESTART_TAILSCALE
- TAILSCALE_UP

Important behavior:
- No generic shell, CMD, PowerShell, arbitrary executable, arbitrary path or remote payload action is added.
- TAILSCALE_STATUS reports Windows service state, Tailscale BackendState, a Tailscale CGNAT IPv4, and `tailnet_online`.
- A Tailscale IPv4 is accepted only inside 100.64.0.0/10.
- RESTART_TAILSCALE is GREEN only if the service is Running, BackendState is Running, and a valid 100.64.0.0/10 address exists afterward.
- TAILSCALE_UP invokes only the fixed Tailscale CLI with the single fixed argument `up`.
- If authentication is required, the receipt returns `TAILSCALE_LOGIN_REQUIRED URL=...`; it does not pretend recovery succeeded.
- Upgrade preserves the existing device token, endpoint, device ID, polling interval, Bridge LKG pins, scheduled task, and recovery identity.

Upgrade path:
1. stage the package through the normal non-RDC installer carrier once that carrier is reachable;
2. apply the bounded Supabase action-constraint migration;
3. run the v0.1.4 upgrade;
4. verify heartbeat reports agent_version 0.1.4;
5. run TAILSCALE_STATUS;
6. Bus Test: intentionally put Tailscale into a recoverable offline state, recover through Lifeboat, and independently verify the normal Grandma -> Grandpa Bridge road.

Owner should not be asked to download a chain of repair helpers. A genuine Tailscale account-authentication expiry remains the one legitimate human gate.
