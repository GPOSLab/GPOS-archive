# GPOS Search Bank

Private GPOS research index. Purpose: keep useful searches, findings, sources, verdicts, and follow-up actions in one durable place so research is not lost or repeatedly redone.

## Operating rule
- Record substantive searches that may affect a GPOS decision.
- Keep the query/goal, date, findings, strict verdict, and source links.
- Recheck time-sensitive entries before reuse.
- Disposition: KEEP / IMPROVE / REPLACE / PARK / SHRED.
- Search Bank is not an instruction to install or activate anything automatically. Owner-attention decisions remain with the Owner.

---

## SB-001 — Scheduling beyond native ChatGPT task limits
**Date:** 2026-09-10
**Goal:** Find a legitimate no/low-cost way to schedule AI work without upgrading to ChatGPT Pro, including websites/apps that could provide scheduling.

### Key findings
1. ChatGPT Scheduled Tasks exist across eligible plans; active-task limits vary by tier. External services do not legitimately bypass native ChatGPT limits.
2. OpenAI API billing is separate from ChatGPT Plus/Pro. Any external scheduler that calls OpenAI officially will incur API usage costs, even if the scheduler itself is free.
3. Google Apps Script provides time-driven triggers and generous consumer quotas; potentially a very low-complexity scheduler.
4. GitHub Actions supports cron schedules (minimum 5-minute interval) and is free on standard hosted runners for public repositories; private repositories receive included free minutes depending on plan.
5. Pipedream supports hosted cron/scheduled workflows on a free tier, subject to daily credits and active-workflow limits.
6. Make Free provides 1,000 credits/month with a 15-minute minimum interval.
7. Zapier Free provides 100 tasks/month and 15-minute polling, but its free workflows are constrained; weaker fit for frequent AI scheduling.
8. Cloudflare Workers Free supports Cron Triggers, but only 5 cron triggers per account on the free plan; technically elegant but not better than the native 'five' problem if one cron per task is used.
9. n8n Community Edition can be self-hosted and used freely for personal/internal automation, but it requires an always-on host; useful if a home/laptop/server node is reliably online.

### Preliminary strict verdict
- 🟢 BEST LOW-COST CANDIDATES TO TEST: Google Apps Script; GitHub Actions; Pipedream.
- 🟡 CONDITIONAL: self-hosted n8n (excellent control, but depends on always-on hardware); Make Free (simple but limited credits/15-min floor).
- 🟠 WEAKER FIT: Zapier Free (100 tasks/month and two-step constraints); Cloudflare Workers Free if many independent cron triggers are needed (5-cron cap).
- 🔴 NOT LEGITIMATE: trying to bypass or spoof ChatGPT native scheduled-task limits.

### Architecture note
External scheduler → official OpenAI API → desired output/delivery channel. This recreates scheduled AI work but is separate from ChatGPT native Scheduled Tasks and separate from the Plus subscription.

### Sources
- OpenAI Scheduled Tasks: https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt
- OpenAI billing separation: https://help.openai.com/en/articles/9039756-managing-billing-settings-on-chatgpt-web-and-platform
- Google Apps Script installable/time-driven triggers: https://developers.google.com/apps-script/guides/triggers/installable
- Google Apps Script quotas: https://developers.google.com/apps-script/guides/services/quotas
- GitHub Actions workflow schedule syntax: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- GitHub Actions billing: https://docs.github.com/en/billing/concepts/product-billing/github-actions
- Pipedream scheduled workflows: https://pipedream.com/docs/workflows/building-workflows/triggers
- Pipedream pricing: https://pipedream.com/docs/pricing
- Make pricing: https://www.make.com/en/pricing
- Zapier free plan: https://help.zapier.com/hc/en-us/articles/32337438839565-What-s-included-in-Zapier-s-Free-plan
- Cloudflare Workers Cron Triggers: https://developers.cloudflare.com/workers/configuration/cron-triggers/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- n8n pricing / Community Edition: https://n8n.io/pricing/

### Next useful test
Design one harmless daily scheduled prompt using the top candidate and estimate actual monthly OpenAI API cost before connecting anything.

