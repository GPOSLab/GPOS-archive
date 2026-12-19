# GPOS v0.1.2 test plan

Run the Actor against a small, diverse set of public sites before Store publication.

Acceptance checks:

1. Successful site produces exactly one dataset row.
2. `mailto:` email is captured and source page is preserved.
3. `tel:` phone is captured and normalized.
4. Social links are grouped by platform and share links are not intentionally followed.
5. Contact/About page discovery stays on the same hostname.
6. Invalid URL does not crash the entire batch.
7. HTTP 404/403/429 or timeout becomes an `errors` entry rather than a run failure.
8. Duplicate contacts are removed.
9. JSON-LD Organization name is extracted when present.
10. No login, CAPTCHA, robots bypass, credential use, or hidden/private endpoint access.
11. Dataset schema renders the overview fields correctly in Apify Console.
12. PPE test does not exceed the run's maximum-charge limit.
13. Default test input completes with a non-empty dataset in under Apify's automated Store-test limit.
14. Documentation/code examples and bare numeric IDs are not emitted as phone numbers.
15. A real `tel:` link still produces a normalized phone number after the stricter filter.
