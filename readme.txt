Open Brain Claude Code Session Logger
====================================

What this project is
--------------------
This is a small Python pipeline that:
  1. reads Claude Code session JSONL logs from ~/.claude/projects,
  2. extracts session metadata into a local SQLite database,
  3. generates brief task summaries for pending sessions,
  4. formats sessions for export to an Open Brain MCP endpoint.

Current status
--------------
- The Python package files compile cleanly: `collector.py`, `summarizer.py`, `exporter.py`, and `scheduler.py` are syntactically valid.
- The database initialization and session collection logic exist.
- The summarizer currently uses placeholder summaries and does not yet call a live Claude API.
- The exporter prints export payloads and does not currently perform a real HTTP POST.
- The scheduler module can orchestrate the pipeline in one-shot or scheduled mode.

Files created
-------------
- src/collector.py
- src/summarizer.py
- src/exporter.py
- src/scheduler.py
- src/__init__.py
- requirements.txt
- config/devices.json
- readme.txt
- agents.md

How to run
----------
1. Install dependencies:
   python -m pip install -r requirements.txt

2. Run the pipeline once:
   python src\scheduler.py --test

3. Run the scheduler interactively:
   python src\scheduler.py

What to fix next
----------------
- Implement `SessionSummarizer.summarize_batch()` to call the Claude Haiku API.
- Implement `SessionExporter.push_batch()` to send a real HTTP request.
- Add configuration loading and environment support for API keys.
- Add session retention cleanup and error handling.

Notes
-----
- The local database is `./logs/sessions.db`.
- The source expects Claude Code session files under `~/.claude/projects`.
- The `devices.json` file is a sample configuration placeholder.
