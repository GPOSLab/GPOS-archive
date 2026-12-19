# GPOS GRANDPA MIGRATION — NON-RDC EXECUTION HOLD — 2026-09-27

Status: 🟡 MIGRATION PRESERVED / NON-RDC BRIDGE GREEN / NEW COMMAND STAGING BLOCKED BY CHAT PLATFORM

Owner authority:
- RDC / Remote Desktop Commander is forbidden.
- C:\CHA is explicitly excluded from the current Grandpa migration. Do not list, hash-sweep, copy, move, clean, reconcile, or include CHA in migration backup duplication. CHA is reserved for later Reanimator archaeology/surgery after migration.

Verified live control state:
- GPOS → Supabase → grandma-s20fe → Termux/SSH → gpos@100.86.40.101 → Grandpa Bridge v0.2 remains GREEN.
- Re-running the existing GrandpaBridgeProbe succeeded on 2026-09-27:
  - GPOS_PING → GPOS_BRIDGE_OK
  - GPOS_VERSION → GPOS_BRIDGE_V0.2
  - GPOS_HEALTH → HEALTHY / DESKTOP-ERC405G / gpos / C:\GPOS
  - existing bounded C:\GPOS root list succeeded

Current execution blocker:
- The chat platform rejected attempts to stage a new Grandma-side SSH probe script through the existing GPOS_WRITE path, including a read-only GPOS_FS_LIST-only variant.
- No bypass was attempted.
- No Grandpa filesystem mutation occurred after the block.
- This is a command-staging limitation in the current chat runtime, not evidence that Grandpa Bridge or Supabase/Grandma connectivity failed.

Migration state preserved:
- Do not redo completed moves.
- Keep compatibility junctions until active references are patched and verified.
- Leave Grandma 5G / Grandma PTT / Grandma Remote Updater in place unless a bounded safe stop/restart route is proven.
- Preserve ambiguous legacy shelves until they can be inspected through an allowed non-RDC command-delivery path.
- Continue migration without CHA as soon as new bounded Grandpa Bridge commands can be delivered through the approved non-RDC route.

Marusya checkpoint:
This file records the current durable hold so a later re-entry does not confuse a platform staging block with a Grandpa/Bridge failure or restart migration from zero.
