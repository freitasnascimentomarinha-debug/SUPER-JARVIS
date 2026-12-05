# Asset Registry

Owner: Muse, for the user. Timezone: America/Sao_Paulo.
Created: 2026-12-04, Phase 0.

Purpose: one inventory of everything Muse manages for the user, so nothing is created without being registered, and nothing is judged without being listed.

## How to use

When a new asset is created — a file, job, hook, skill, connector, permission or project — register it here in the same turn, with its type, location, and status.

## Assets

### Files created in Phase 0 (2026-12-04)

| Asset | Type | Location | Status |
|-------|------|----------|--------|
| Improvement log | record file | ~/workspace/improvements/improvement-log.md | active |
| Regression checks | record file | ~/workspace/improvements/regression-checks.md | active, empty |
| Asset registry | ledger | ~/workspace/improvements/asset-registry.md | active |
| Adoption ledger | ledger | ~/workspace/improvements/adoption-ledger.md | active |
| Delivery registry | ledger | ~/workspace/improvements/delivery-registry.md | active |
| Research targets | ledger | ~/workspace/improvements/research-targets.md | active |
| Append-only lifecycle policy | policy file | ~/workspace/improvements/append-only-lifecycle.md | active |
| Operations kit source (English) | source file | ~/workspace/muse-agent-operations-kit/muse-agent-operations-kit.en.md | reference only, Version 1.9 (2026-12-03) |

### Existing mechanisms kept as canonical (not duplicated)

| Asset | Type | Location / note | Status |
|-------|------|-----------------|--------|
| AGENTS.md | principles file | ~/AGENTS.md — mostly initial template, to be consolidated in Phase 1 | active |
| MEMORY.md | long-term memory | ~/MEMORY.md | active |
| Daily memory logs | record files | ~/memory/2026-12-03.md, 2026-12-04.md, plus bank/, people/, groups/ | active |
| Background self-improvement | scheduled jobs | Described in ~/docs/self_improvement.md — hourly memory upkeep and relationships, daily idea curation, studying and skill review, nightly dreaming | active, canonical |
| System skills | skills | /opt/muse/skills/ — about 50 system skills | active |
| Custom skills | skills | ~/workspace/custom-skills/ — the skill library in this kit | active |
| Connectors | connectors | Whatever the user has connected (e.g. Google Docs, Drive, Calendar, Sheets, Gmail, Canva, WhatsApp, Instagram Messages, Asana, Zapier, Agentman Skills, Runway). Connect any missing ones before relying on them. | active |

## Operating model

For each core mechanism, one line: what failure it prevents, what signal shows it is working, and when to change or stop it. To be filled in during weekly review, starting 2026-12-11.

| Mechanism | Prevents | Working signal | Change / stop when |
|-----------|----------|----------------|--------------------|
| Improvement log | Fixes forgotten in chat | Cases have a countermeasure reflected in a file | No cases for a month and no recurrences — review, do not delete silently |
| Regression checks | Judging by impression | Each case has a pass/fail check with evidence | A check never fires — review or retire it |
| Asset registry | Unregistered assets drifting | New assets appear here the same turn they are created | Duplicates another inventory — consolidate |
