# Beerlicity — Migration Freshness Receipt

Date: 2026-09-11
Purpose: current evidence receipt for inventorization / Tom security-boundary retest.
Status: GREEN for current migration freshness at time of check.

## Live Supabase
Project: Beerlicity pub
Project ref: huwzufjqhghxbtoqxeby
Status: ACTIVE_HEALTHY
Applied migration count: 23
Latest applied migration: 20260910152947_create_character_xp_bank_v1

## GitHub main
Repository: Jopa66613/Beerlicity
Default branch: main
Latest commit SHA: 2ec58684c93371ec81554fb585e32ddb9fe95e05
Latest commit message: Create Character XP Bank v1
Latest commit created: 2026-09-10T15:30:41Z
Migration file in latest commit: supabase/migrations/20260910152947_create_character_xp_bank_v1.sql

## Freshness conclusion
- No RED migration drift was observed in this check.
- Supabase reports 23 applied migrations.
- The latest applied Supabase migration and the latest migration on GitHub main match by version/name.
- GitHub main's newest commit creates that same migration file.
- Historical counts such as 18 or 21 remain history and must not be treated as current.

## Boundary
This is a dated evidence receipt, not permanent authority. A future migration change must produce a new live freshness check. The long-term automation candidate remains a Migration Freshness Gate that compares the full live Supabase migration set with GitHub main automatically.
