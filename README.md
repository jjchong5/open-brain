# Open Brain Workspace

Personal Open Brain workspace built on top of the upstream [OB1](https://github.com/NateBJones-Projects/OB1) project.

This repo currently contains:

- Supabase Edge Functions for Open Brain MCP workflows
- Custom MCP functions for job hunt and professional CRM use cases
- A Claude `auto-capture` skill installed locally in `.claude/skills/auto-capture`

## Why This Repo Exists

This is a working customization repo rather than a clean mirror of upstream OB1. The upstream project remains the source reference for broader Open Brain patterns and components, while this repo tracks my local implementation and experiments that are worth keeping in version control.

## Current Structure

- `supabase/`: local Supabase config plus Edge Functions
- `.claude/skills/auto-capture/`: installed Claude skill for capturing session summaries and next actions into Open Brain

## Safety Notes

- No live database contents are stored in this repository
- Secrets should stay in environment variables or local `.env` files, not in git
- This repo is configured to ignore local temp output, editor-local settings, and Supabase temp files

## Upstream

- Personal repo remote: `origin`
- Source project remote: `upstream` -> `https://github.com/NateBJones-Projects/OB1.git`
