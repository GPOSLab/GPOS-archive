# GPOS KeyGen / Lil Baker — bounded v13 usability scope

**Owner input:** Android 9 Samsung Galaxy S8 has a damaged screen; downloads from the ChatGPT app are unreliable. Minimize taps and stop asking for downloaded .py/ZIP artifacts. Keep existing GPOS factory, GitHub/RDC/Drive prohibited, KeyGen release first, and cap optional improvements at two before freeze.

## Status as of October 29, 2026

- Lil Baker `gpos-s8-keygen-lilbaker-v1` ACTIVE v11, provider SHA `bf9432b1f8ff5f84cd099dd29132f51769dec622caf2ce4131c20e4deb5700b5` (verified read-only this turn).
- Native v11 synthetic test manually authorized by Owner **this turn**; card prepared with SHA `de43e219f9d57cced62f76177035fc218aee57ca324392f367365499ef5f4f76`; card `bash -n` PASS, no phone execution yet.
- No permanent key, live real signing, updates, installation, release, or new production authority.

## Exactly two candidate improvements, not deployed

1) **Lil Baker v12 — one-command Termux launch.** Add a small immutable-trust-root local Termux launcher callable as `kg` (or an existing-shortcut alias), sourced through qualified bakery machinery; it requests the authorized recipe, checks an independent pinned hash or authenticated signed manifest, then executes only the Owner-approved synthetic/test build. No manual .py/ZIP or repeat long command. Installation/setup on Grandma is an Owner stage and must be separately consented to. Preserve offline last-known-good launch and explicit rollback. Avoid self-validating an attacker-controlled hash header from the same untrusted response.

2) **Lil Baker v13 — automatic sanitized receipts and clear HOLD.** After a run, capture a short nonsecret run ID, component version/source digest, PASS/HOLD, precise failure class, and only public verifier evidence. Deliver to the existing GPOS evidence system through a separately authorized narrow receipt route, with access control, data-minimization, retention, no private keys/passwords/Hands token in logs. No remote shell; existing S8 Hands PING/TOOLS contract must NOT be silently repurposed. Show a simple green/amber/red terminal verdict and require no screenshot except on a failed receipt. Qualify actual end-to-end device submission before claiming automatic collection.

**Freeze:** After these *two* separately authorized and tested increments, stop optional v14+ work and return to official KeyGen permanent signing custody, two independent backup restores, release and installation gates. Any v12/v13 feature must not block already approved native signing proof or break current v11 delivery. If automation is disproportionately complex, defer it until after KeyGen rather than prolonging the project.

**Owner stage now:** One manual Termux v11 test, return a screenshot of public final result. No file courier. **GPOS stage afterward:** classify genuine phone evidence once and reuse prior qualifications.

**GPOS opinion:** GREEN candidate priorities, YELLOW not built. **Independent DM:** YELLOW; prioritize actual KeyGen completion and stop if v12/v13 scope threatens release schedule. **Marusya:** preserve current vs proposed. **Bone Watch:** candidate reduced tap count with a protected trust root and sanitized receipts; no Bone or XP claim.
