# Handoff Prompt: Daily Combined Activity Report

Build a daily report pipeline for Open Brain that summarizes what Open Brain and Omega-memory know about the day.

Output targets:

- Open Brain capture as a concise durable summary
- local file at `C:\\Users\\jjcho\\code\\open-brain\\daily\\YYYY-MM-DD-daily-report.md`

Report should summarize:

- work completed on projects
- coding takeaways and bugs fixed
- events attended
- other notable time spent
- new todos
- completed todos
- open questions or follow-ups

Future-friendly placeholders are fine for:

- smart ring data
- scale data
- Google Calendar data

Requirements:

1. Reuse the ownership model from `docs/ob-omega-integration-plan.md`.
2. Prefer a normalized internal report object before rendering markdown or Open Brain text.
3. Keep local report file generation separate from Open Brain capture so failures are easier to debug.
4. Add conservative task reconciliation output:
   - `new_todos`
   - `likely_completed`
   - `needs_review`
5. Document how the report can be run nightly and manually.
6. Treat Omega-memory as the first source and Open Brain as the aggregation target in v1.

Success criteria:

- One command or entry point can generate the report for a target date.
- The local markdown file is readable without reopening the code.
- The Open Brain capture version is shorter and durable.
