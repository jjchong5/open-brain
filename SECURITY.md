# Security Notes

This repository is public, but it should not contain live credentials or database contents.

## What Must Never Be Committed

- API keys
- Supabase service role keys
- MCP access keys
- `.env` files with real values
- SQL dumps or exported personal data

## Current Auth Model

The Edge Functions in this repo use:

- Supabase service-role credentials stored as environment variables or Supabase secrets
- A shared `MCP_ACCESS_KEY` gate for MCP endpoints

## Operational Recommendations

- Rotate `MCP_ACCESS_KEY` if it has ever been shared in a URL, screenshot, or chat
- Prefer passing access keys in headers instead of query parameters when your client supports it
- Rotate service-role and API keys immediately if they are ever committed or logged
- Keep separate credentials for local development and hosted environments
- Review Supabase function logs for unexpected requests after initial deployment

## Public Repo Caveat

Making a repository private later does not guarantee previously exposed material is gone. Treat any committed secret as compromised and rotate it.
