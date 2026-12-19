# DONKEY'S LABORATORY — STATUS / EVIDENCE LOG
**Checkpoint:** 2026-09-10

## Remote-control foundation
🟢 Remote Desktop Commander came online automatically after the laptop was turned on.  
🟢 Remote ping succeeded.

## Proven file operations
🟢 Create file.  
🟢 Read file.  
🟢 Edit / append.  
🟢 Rename file.  
🟢 Create directory.  
🟢 Move file.  
🟢 Read file after move.  
🟢 Read folder inventory.  
🟢 Read file metadata.

## Proven execution
🟢 Run PowerShell script remotely.  
🟢 Verify output by writing a receipt file and reading it back.

## Search
🟢 Find a hidden test file by filename from a broader folder.  
🟢 Find the same file by unique text inside it.

## Test #9 — Controlled download
🟢 Downloaded RFC 1149 to the proving folder.  
🟢 Verified file size: 3215 bytes.  
🟢 Verified SHA-256:
`A8660FA4F47BD5E3DB1CD5D5BAAD983D8B6F3F1E8A1A04B8552F3C2CE8F33C18`  
🟢 Opened/read the downloaded content successfully.

## Test #10 — Parameterized script
Script:
`DRC_10_ORDER.ps1`

Input 1:
`BEER`

Verified output:
`DONKEY RECEIVED: BEER`

Input 2:
`ONION`

Verified output:
`DONKEY RECEIVED: ONION`

### Test #10 note
🟡 First launch returned exit code 1.  
A process-only execution-policy bypass was used for the retry; no Windows policy/settings were changed.  
Both subsequent runs exited successfully and output was verified.

### Mouse Hole
🐭 The saved output receipt displayed odd leading encoding characters before `DONKEY`.
The BEER / ONION values were correct.
Classify as cosmetic encoding/formatting issue to revisit later, not as a functional failure.

## Current position
🟢 Tests through #10 are sufficient to continue the laboratory.  
➡️ Next: **Test #11 — structured data.**

## Boundary
🟣 Real Beerlicity backend construction remains parked.
