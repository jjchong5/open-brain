# Open Brain Workspace

Personal Open Brain workspace built on top of the upstream [OB1](https://github.com/NateBJones-Projects/OB1) project.

This repo packages a practical Open Brain stack for personal knowledge capture plus two workflow extensions:

- Core Open Brain MCP server for searching and capturing thoughts
- Professional CRM MCP server for relationship tracking
- Job Hunt MCP server for application pipeline management
- Claude `auto-capture` skill for end-of-session capture into Open Brain

## Why This Repo Exists

This is a working customization repo rather than a clean mirror of upstream OB1. The upstream project remains the source reference for the broader Open Brain ecosystem, while this repo tracks my local implementation, setup, and extensions that are worth keeping in version control.

## Repo Layout

- `supabase/config.toml`: local Supabase project config
- `supabase/functions/open-brain-mcp/`: core Open Brain MCP server
- `supabase/functions/professional-crm-mcp/`: professional relationship tracking MCP server
- `supabase/functions/job-hunt-mcp/`: job search pipeline MCP server
- `supabase/migrations/`: database schema for the core system and extensions
- `supabase/seed.sql`: placeholder seed file for local resets
- `supabase/README.md`: setup notes, required secrets, and migration overview
- `.claude/skills/auto-capture/`: Claude skill for capturing session summaries and next actions

## Quick Start

1. Create a Supabase project and enable `pgvector`
2. Apply the SQL in `supabase/migrations/`
3. Configure the required secrets listed in [`supabase/README.md`](supabase/README.md)
4. Deploy the Edge Functions from `supabase/functions/`
5. Connect your MCP client and Claude skill

## Safety Notes

- No live database contents are stored in this repository
- Secrets should stay in environment variables or Supabase secrets, not in git
- The repo ignores local temp output, editor-local settings, `.env` files, and Supabase temp state
- Review [`SECURITY.md`](SECURITY.md) before deploying publicly reachable endpoints

## Upstream

- Personal repo remote: `origin`
- Source project remote: `upstream` -> `https://github.com/NateBJones-Projects/OB1.git`
