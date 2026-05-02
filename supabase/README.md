# Supabase Setup

This directory contains the database and Edge Function pieces for this Open Brain workspace.

## Included Functions

- `open-brain-mcp`: core thought capture and semantic search
- `professional-crm-mcp`: professional contacts, interactions, and opportunities
- `job-hunt-mcp`: companies, postings, applications, interviews, and job contacts

## Required Database Objects

Apply the migration files in `supabase/migrations/` to create:

- The core `thoughts` table and `match_thoughts` / `upsert_thought` functions
- The `daily_reports` table for durable day summaries
- Professional CRM tables
- Job Hunt tables

## Required Secrets

Set these in your hosted Supabase project before deploying the functions:

- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY`
- `MCP_ACCESS_KEY`
- `DEFAULT_USER_ID`
- `OPENROUTER_API_KEY` for `open-brain-mcp`

## Notes

- `verify_jwt` is disabled for these MCP endpoints, so `MCP_ACCESS_KEY` is the primary gate
- `DEFAULT_USER_ID` is currently a single-user pattern for the CRM and job hunt functions
- `seed.sql` is intentionally a placeholder so `supabase db reset` works without a missing-file error
