# GPOS GRANDPA CONTROL ROAD INCIDENT — 2026-09-28

Status: 🟠 GRANDPA REACHABLE / SSH PORT 22 UNREACHABLE / NON-RDC REMOTE RECOVERY EXHAUSTED

## Live evidence
- Supabase `grandma-relay` Edge Function is ACTIVE deployment v12.
- Grandma relay client reports `GPOS_GRANDMA_RELAY_CLIENT_V7_OK`.
- Termux self-test confirms `sh`, `curl`, `base64`, and `ssh` are available.
- Direct Tailscale reachability from Grandma to Grandpa `100.86.40.101` is GREEN: 2/2 ICMP replies, 0% loss.
- SSH connection to `100.86.40.101:22` times out before authentication.
- Same SSH path had succeeded earlier on 2026-09-28 and began timing out later, so this is a regression, not an unqualified route.
- Grandpa HTTP service on `100.86.40.101:8787` is reachable. `/health` returns READY, authentication ENABLED, execution DISABLED.
- Grandpa HTTP service on `100.86.40.101:8788` is reachable. `/health` returns READY, authentication ENABLED.
- Bounded GET-only discovery found no `/status`, `/version`, `/capabilities`, `/docs`, or `/openapi.json` recovery surface on either service.

## Classification
Tailscale transport and Grandpa host availability are GREEN. Grandma relay/Termux are GREEN. The failure is isolated to Windows SSH / TCP port 22 (service/listener/firewall lane). Existing 8787/8788 services are not to be repurposed as a generic shell; 8787 execution is deliberately disabled and 8788 remains package/APK-specific.

## Side finding
Relay log contains historical/stale V7 syntax-error entries (`unexpected token &&`, line 337), but the currently responding relay client is executing commands normally. Local staged `.v7` and active relay-client file have different hashes; investigate separately after the control road is restored. This side defect is not sufficient to explain the current TCP/22 timeout.

## Recovery boundary
RDC remains forbidden. No new install, ACL weakening, generic remote shell, or execution enablement was introduced. Remote recovery routes available under current authorization cannot start or repair Windows OpenSSH while TCP/22 is unreachable.

## Next exact action
Locally on Grandpa, restore the Windows `OpenSSH SSH Server` (`sshd`) service/listener and verify its firewall allowance. Then immediately re-run `GPOS_VERSION` through the existing Grandma→Termux→SSH→Grandpa Bridge route.
