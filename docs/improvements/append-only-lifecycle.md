# Append-Only Lifecycle Policy

Owner: Muse, for the user.
Created: 2026-12-04, Phase 0.

Purpose: history is not rewritten. Corrections are added, not pasted over the original.

## Rules

1. Records in the improvement log, ledgers, and memory are append-only. Do not delete an entry to hide a mistake.
2. To correct something, add a new entry that says what it replaces, when, and why. Keep the old entry visible.
3. In MEMORY.md, a superseded claim is corrected in place with a note of what changed, so the current account stays clear. In dated notes, add an explicit correction naming what it replaces.
4. Archiving is allowed: when a case is confirmed effective and has not recurred for a while, its details may move to a monthly archive, leaving a one-line summary and a reference on the current side. Unresolved, unmeasured, or recurring cases stay on the current side.
5. Machine data (logs, execution records) may be rotated and aggregated by script; it is not loaded as prose.
6. Deleting user data always needs the user's confirmation beforehand, per the autonomy agreement. This policy does not override that.
