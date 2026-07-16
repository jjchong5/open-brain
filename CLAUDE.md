# Open Brain

This repo (`jjchong5/open-brain`) is the user's personal **Open Brain** memory system — both the deployed server source AND a local session exporter. Two distinct pieces live here — don't conflate them:

1. **The deployed MCP server** — `supabase/functions/open-brain-mcp/index.ts` (plus `professional-crm-mcp`, `job-hunt-mcp`) and `supabase/migrations/*.sql`. This IS the actual live source for `https://ndcwehraiwlhlxjgoykp.supabase.co/functions/v1/open-brain-mcp`. Originally built from **[NateBJones-Projects/OB1](https://github.com/NateBJones-Projects/OB1)** (the open-source "Open Brain" project by Nate B. Jones) but customized/deployed here — treat THIS repo's `index.ts` as ground truth for this user's instance, not the upstream template, since they can diverge.
2. **The Claude Code session exporter** (`src/`, Python) — see [agents.md](agents.md). Unfinished/WIP: reads local Claude Code session logs, meant to summarize and push them to Open Brain, but summarization and the HTTP push are still stubbed.

## The deployed system

This user's deployed instance:
- Supabase project ref: `ndcwehraiwlhlxjgoykp`
- Core MCP endpoint: `https://ndcwehraiwlhlxjgoykp.supabase.co/functions/v1/open-brain-mcp`
- CRM extension endpoint: `https://ndcwehraiwlhlxjgoykp.supabase.co/functions/v1/professional-crm-mcp`

Full architecture notes (schema, auth mechanism, extension list) are kept in this Claude Code project's **memory** system (see `openbrain_architecture.md` and related files there) rather than duplicated here, since memory persists across sessions automatically. Ask Claude to recall Open Brain context if picking this up fresh.

## Credentials

All secrets live in `.env` in this folder (gitignored, never commit). See `.env.example` for the expected keys. Do not paste secret values into chat — read/write `.env` directly on disk.

## Known gotcha: connecting AI clients to the MCP server

The Open Brain server authenticates via a static key (`MCP_ACCESS_KEY`), not OAuth. Claude Desktop/claude.ai and ChatGPT's connector UIs cannot send custom headers, so for those clients, the key must be passed as a URL query parameter, not a header:

```
https://ndcwehraiwlhlxjgoykp.supabase.co/functions/v1/open-brain-mcp?key=<MCP_ACCESS_KEY>
```

Leave OAuth Client ID/Secret blank in claude.ai's connector settings — this server isn't a real OAuth provider. For clients that DO support custom headers (Claude Code CLI, mcp-remote-based tools), prefer the header form (`x-brain-key: <key>`) instead, since query-param keys end up sitting in more places (browser history, connector settings UI).

This is documented upstream in OB1's own FAQ, not a workaround specific to this setup.
