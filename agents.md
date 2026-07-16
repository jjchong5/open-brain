# Open Brain MCP Agent Documentation

> For the broader picture (the deployed Supabase MCP server, upstream OB1 project, credentials, connector setup), see [CLAUDE.md](CLAUDE.md) in this same folder. This file covers only the local Python exporter pipeline below.

## Purpose

This repository contains a lightweight Python pipeline to collect Claude Code session metadata, summarize it, and prepare it for export to an Open Brain MCP endpoint.

## Files

- `src/collector.py`
  - Reads `.jsonl` session files from `~/.claude/projects`
  - Extracts metadata into SQLite
- `src/summarizer.py`
  - Selects pending sessions
  - Generates placeholder summaries
  - Writes summaries back to the database
- `src/exporter.py`
  - Selects summarized sessions
  - Formats the payload for Open Brain
  - Marks export-ready sessions as exported
- `src/scheduler.py`
  - Orchestrates the end-to-end pipeline
  - Supports one-shot and scheduled execution

## Current Implementation Status

- ✅ Python files compile successfully.
- ⚠️ Summarization is not integrated with live Claude API yet.
- ⚠️ Exporting does not yet make real HTTP requests.
- ⚠️ `config/devices.json` is sample configuration only.

## How to Use

1. Install dependencies:
   ```
   python -m pip install -r requirements.txt
   ```
2. Run a one-shot pipeline:
   ```
   python src\scheduler.py --test
   ```
3. Run scheduler mode:
   ```
   python src\scheduler.py
   ```

## Next work items

- Implement real Claude Haiku summarization in `src/summarizer.py`
- Implement API POST in `src/exporter.py`
- Add environment config for API keys and endpoints
- Add database retention policy cleanup
- Add tests for collection, summarization, and export flows
