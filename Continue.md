# Continue

## Session Snapshot

Date: 2026-04-03
Repo: `C:\Users\jjcho\code\open-brain`
Public GitHub repo: `https://github.com/jjchong5/open-brain`
Upstream: `https://github.com/NateBJones-Projects/OB1`
Branch: `main`

## What We Did

- Confirmed `NateBJones-Projects/OB1` is the correct upstream project
- Initialized this workspace as its own git repo instead of treating it as a direct clone
- Added `origin` for `jjchong5/open-brain` and `upstream` for the OB1 source repo
- Created and pushed these commits:
  - `bc47c9e chore: install OB1 auto-capture Claude skill`
  - `a177252 feat: add initial open-brain workspace`
  - `47be76d docs: add setup, schema, and security notes`
- Cleaned the public repo before pushing:
  - removed empty `package.json` and `package-lock.json`
  - kept generated PDF output out of git
  - ignored `.env`, temp folders, local editor settings, and Supabase temp state
- Added public-facing polish:
  - `README.md`
  - `SECURITY.md`
  - `LICENSE.md`
  - `supabase/README.md`
  - `supabase/migrations/` for core Open Brain, Professional CRM, and Job Hunt schemas
  - `supabase/seed.sql` placeholder so local reset does not fail on a missing seed file

## Security Review Summary

- No live secrets or database contents were found in the committed tree
- Main remaining security caveats are architectural, not committed leaks:
  - MCP endpoints rely on `MCP_ACCESS_KEY`
  - some functions accept access keys in query parameters
  - `verify_jwt` is disabled for `open-brain-mcp`
  - CRM and Job Hunt functions currently use a single-user `DEFAULT_USER_ID` pattern

## Current Repo Shape

- Core thought capture/search function: `supabase/functions/open-brain-mcp/`
- Professional CRM function: `supabase/functions/professional-crm-mcp/`
- Job Hunt function: `supabase/functions/job-hunt-mcp/`
- Claude skill: `.claude/skills/auto-capture/SKILL.md`

## Best Next Steps

1. Rotate `MCP_ACCESS_KEY` if it has ever been shared in a URL, screenshot, or chat
2. Add deployment notes or example MCP connection configs to the README
3. Decide whether to harden auth by preferring headers only and/or enabling stronger endpoint auth
4. Consider adding screenshots or a short architecture diagram for GitHub visitors

## Notes For Next Session

- The repo is publicly live and reasonably presentable
- If making more public-facing changes, keep the repo focused on source/config/docs rather than generated artifacts
- Prompt Jonathan to commit after the next working feature or repo improvement
