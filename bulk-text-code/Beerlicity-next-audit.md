# Beerlicity — next audit carry-forward

User instruction, 2026-09-06: Remember to fix these on the next audit. Defer work until that audit. No game building; Shove Ha’penny is for much later.

Reference hardening commit: 60482ae0a7c4d0486187795f282bfe48330ea2b7 (v11.22 committee release hardening).

1. Exact production commit: verify approved GitHub main state against Netlify published production deployment, ready status and exact commit_ref. Prior recorded production drift is historical evidence, not a verified current condition. Diagnose and fix any remaining drift; do not claim SHIP without evidence.
2. Runtime build marker: inspect the running page for v11.22-committee-release-hardening (or the intended later release marker). The label alone does not prove the exact commit or successful enhancement loading. Match runtime evidence to deployment provenance.
3. Authentication: retest fresh post-verification sign-in with KuzyaTestUser or designated replacement, then sign-out and return to guest state. The prior recorded failed sign-in stays unresolved until passing live evidence exists. Do not backfill policy consent.
4. Demo reset regression: create Missing Pints case, reset demo data, confirm both visible case and beerlicity-p2-claim-details-v11.20 storage are cleared, including after reload.
5. Complete outstanding rendered desktop/mobile reward, demo Till/history, Missing Pints/support and beginner-guide checks. Verify P2/P3 independent loading. Fix proven defects without redesign or Ledger changes.
6. Reconcile current launch blockers for real authentication/email, providers/tracking, support delivery, payouts, operator identity and age/geography rules. Distinguish a demo/source checkpoint from a real-rewards launch. Do not invent unresolved business decisions.

Use current repository release rules and live evidence during the next audit. Apply Dirty Thirteen and the required 13×13 release gate; never present unchecked items as passing. This note records pending work, not completed fixes or a completed audit.
