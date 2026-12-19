# GPOS Grandpa Lifeboat v0.1.5 — ZERO-TOUCH UPDATE CANDIDATE

Purpose: remove Owner hands from future Lifeboat upgrades.

New bounded actions:
- SELF_UPDATE — fetches only the server-approved current release over the existing authenticated Lifeboat HTTPS channel, enforces <=1 MiB package size, exact package/agent/helper SHA-256, runs staged self-test, posts a receipt, exits, then a locally generated activator atomically swaps files and rolls back on any failure.
- TAILSCALE_UP — fixed `tailscale.exe up` only; returns login-required instead of pretending success.

Security boundaries:
- no generic shell / command / path / URL from the caller;
- SELF_UPDATE accepts no caller payload; release metadata comes only from authenticated `/release/current`;
- only two fixed payload filenames are accepted: `lifeboat_agent.ps1` and `jenny_recovery_helper.ps1`;
- release package size capped at 1 MiB;
- SHA-256 verified before staging and after activation;
- system/device token, endpoint, poll interval and scheduled-task identity are preserved;
- local activation creates backup and automatic rollback receipt.

Candidate release SHA-256: `4CD574702EF320AB57C6EA512F77EDBA170C3952161706F86A0E66D4FDC76364`
Agent SHA-256: `AD9E555F611307B7577EA5B13342B6E750C877FB4182DD46E5C189523997C399`
Helper SHA-256: `39817AEAE7C718631480589F418C3354977A1F75AD5A1B053F9A5F29DA51F1A0`

Important bootstrap truth: installed v0.1.3 cannot invoke SELF_UPDATE because that verb does not exist in its local allowlist. v0.1.5 prevents recurrence after first activation, but does not magically bypass the already-stranded v0.1.3 bootstrap.
