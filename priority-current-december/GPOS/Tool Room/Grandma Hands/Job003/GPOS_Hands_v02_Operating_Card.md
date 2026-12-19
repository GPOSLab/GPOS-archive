# GPOS Hands v02 — operating card
Job003 / LAB17 / December 2, 2026 Toronto

Purpose: bounded receive-and-report, not remote execution.
Core: v20; deployed digest e60414ce6647c6d0976f9e57512b5c4aa4e757e60bd8452640f8044e4c915027.
Client: GPOS_Hands_v02.py, 11000 bytes, SHA256 f093d1c9dfbff8bedc97bdbfd71c07ba1b4a93becfe9697752e41d289ddf831e.
Previous client and existing receipts remain protected.

Local command: bash ~/GPOS/Hands/hands_v02 receive EXPECTED_PARCEL_UUID
Expected: HANDS_V02_RECEIVE_REPORT_PASS REPORT_RECORDED
Then: CHECK in Mission Control; verify timely delivery acknowledgement, exact signed INBOX_VERIFY_V1 observation, and no pending execution jobs.
If HOLD or uncertain: CHECK first. Do not blindly repeat or remove attempt evidence.
STOP stays in place. No parcel execution, background polling, automatic wake, or remote execution authorization.
This card is inert reference material, not a command grant. File delivery alone does not prove local installation or combined operation.
