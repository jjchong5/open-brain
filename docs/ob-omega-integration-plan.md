# Open Brain x Omega-memory Plan

## Goal

Build a small integration layer so Open Brain and Omega-memory help each other without becoming the same system.

- Open Brain should stay the broad personal context store:
  projects, preferences, identity, routines, life context, durable summaries.
- Omega-memory should stay the coding-specific memory:
  bugs fixed, implementation decisions, repo-specific habits, coding takeaways, patterns to reuse.

## Reality Check On Scheduling

Local agent schedulers are convenient, but they are not true cloud jobs.

- Codex automations require your machine to be on, the Codex app running, and the workspace available on disk.
- Claude Desktop Cowork-style scheduled tasks should be treated as local execution and therefore also require your machine to be awake.
- Claude Chrome scheduled tasks may be useful for reminders, but should not be treated as a reliable unattended data pipeline.

Because Omega-memory currently lives locally in WSL, the most reliable first version is:

1. a local script or job that reads Omega-memory
2. writes distilled outputs into cloud Open Brain
3. separately backs up local Omega-memory state to cloud storage at least daily

Convenience automations in Codex or Claude can still exist on top of that core path.

## Recommended Ownership Model

Do not mirror both databases wholesale.

Instead, treat each system as the source of truth for its own lane and exchange only distilled records.

### Open Brain should send Omega-memory

- project context that affects coding work
- durable coding preferences
- current active workstreams
- notable decisions that will matter during future implementation

### Omega-memory should send Open Brain

- concrete coding accomplishments
- bugs fixed and root causes
- implementation patterns worth reusing
- repo or tooling preferences learned from recent work

## Recommended First Version

Do one-way sync first: Omega-memory feeds Open Brain.

Why:

- Omega-memory is already capturing coding history locally
- Open Brain is already cloud-hosted and easier to query across contexts
- one-way sync avoids conflict handling and loop prevention complexity in v1
- it still gives most of the practical value quickly

Only add richer bidirectional exchange after the daily report and backup path are stable.

## Recommended Sync Shape

Use a nightly sync job that produces:

1. a filtered export from Omega-memory for Open Brain
2. a merged daily report
3. optional task reconciliation suggestions
4. optional later export from Open Brain back to Omega-memory

Each exchanged item should carry:

- `source_system`
- `source_id`
- `captured_at`
- `topics`
- `importance`
- `fingerprint`

That prevents loops and makes dedupe possible.

Even in the one-way-first design, keep the normalized metadata fields now so later bidirectional sync does not require a redesign.

## Scheduling Recommendation

### Best long-term

Use a cloud-triggered job for the nightly sync and report generation.

Why:

- it does not depend on your laptop being awake
- it fits nightly maintenance better than an interactive client
- it can write to Open Brain remotely, then optionally push or sync local artifacts later

### Best practical first implementation

Use a small script-driven pipeline scheduled by the operating system or a simple cron-style runner rather than starting with a desktop-agent schedule.

Recommended first runners:

- Windows Task Scheduler from the Windows side
- cron/systemd timer inside WSL if Omega-memory is easiest to access there

This keeps the core ingestion path reliable even when Codex or Claude are closed.

### Good near-term bridge

Keep a Codex automation or Claude Desktop scheduled task as a manual or semi-automatic fallback while the cloud path is still being built.

Recommended split:

- Cloud nightly sync: Open Brain <-> Omega-memory reconciliation and report generation
- Codex manual trigger: rerun sync on demand, inspect output, backfill missed days
- Existing Codex morning automation: AI news digest, later extended to Open Brain capture

## Backup Requirement

Omega-memory is local and should be treated as failure-prone until daily off-machine backup exists.

Minimum requirement:

- back up `omega.db` and any companion config or log files at least once per day
- store backups in a cloud target such as Google Drive, OneDrive, Dropbox, or an object store
- keep at least a short retention window so accidental corruption is recoverable

Recommended first version:

1. create a timestamped export or copy of `omega.db`
2. copy it to a synced cloud folder
3. log backup success or failure
4. optionally keep the most recent 7-14 daily copies

This should be built as a separate workflow from the Open Brain sync so backup health is not tied to summarization success.

## Daily Report Recommendation

Generate one daily report per day and save it in two places:

- Open Brain as a durable summary thought
- local file at `daily/YYYY-MM-DD-daily-report.md`

Suggested sections:

1. Work done
2. Coding takeaways
3. Events and meetings
4. Time use summary
5. Health signals
6. New tasks
7. Completed tasks
8. Open questions

## Task Sync Recommendation

Do not let the first version directly mutate tasks in both systems automatically.

Phase 1 should generate:

- `new_todos`
- `likely_completed`
- `needs_review`

Then either:

- write those into Open Brain as a task-summary thought, or
- expose a review step in Codex before applying updates

That avoids incorrect auto-closing.

## Morning Reports Recommendation

Split morning reports into separate products instead of one giant digest.

### Start first

AI news report:

- easiest because you already have a Codex automation
- just add Open Brain capture after the file is written

### Add second

Calendar and event digest:

- summarize today
- identify must-attend or high-value events
- pull from Google Calendar once that connector flow is ready

### Add later

Personal operating brief:

- priorities
- overdue tasks
- health and recovery context
- project momentum snapshot

## Recommended Build Order

### Under 1 hour

1. Add `daily/` local output path and ignore generated files
2. Document the integration contract and report format
3. Add handoff prompts for the next implementation passes
4. Save the deferred work as Open Brain tasks

### Next small implementation

Extend the existing AI news automation so each run:

1. writes the report file
2. captures a concise version into Open Brain
3. tags it as AI news / morning digest

### After that

Build the daily Omega-memory backup workflow.

### After that

Build the nightly Omega-memory -> Open Brain sync service.

### After that

Build the merged daily activity report.

### After that

Revisit whether any Open Brain -> Omega-memory backflow is still worth adding.

## Data Model Notes

If this repo owns the Open Brain side of the sync, add a dedicated table for integration artifacts rather than overloading `thoughts`.

Suggested future tables:

- `external_memory_items`
- `daily_reports`
- `task_reconciliation_runs`
- `backup_runs`

Use `thoughts` for human-meaningful summaries, not raw sync payloads.

## Upstream Reuse Opportunities

Before building new automation, reuse what already exists upstream in OB1 where possible.

Useful upstream components already identified:

- `recipes/daily-digest/`
  - shows an existing scheduled digest pattern for Open Brain thoughts
  - useful as a template for morning and daily report prompts
- `recipes/google-activity-import/`
  - shows a proven pipeline for filtering noisy external data, summarizing it, and inserting durable thoughts
  - useful as a template for Omega-memory ingestion and later Google Calendar or health-data import
- `integrations/` and `extensions/`
  - useful examples for how the upstream project separates domain extensions from integrations

No upstream feature found yet appears to provide an off-the-shelf Open Brain <-> Omega-memory sync, so that part still looks custom.

## Open Questions

- What interface does Omega-memory expose today: MCP, API, local files, or database?
- Where can a cloud job safely reach both systems?
- Should daily reports be committed nowhere, synced by Drive, or left only local?
- What should count as an "important" item for cross-pollination?
- Which task system is authoritative?
