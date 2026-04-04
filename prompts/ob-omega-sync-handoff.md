# Handoff Prompt: Open Brain x Omega-memory Nightly Sync

Implement the first safe version of Omega-memory to Open Brain sync, with room to expand later.

Constraints:

- Open Brain is the broad personal-context system.
- Omega-memory is the coding-specific memory system.
- Do not start with full bidirectional mirroring.
- Phase 1 should primarily move distilled, important items from Omega-memory into Open Brain.
- Prevent sync loops with `source_system`, `source_id`, and `fingerprint`.
- Prefer a cloud-capable design, but also leave a manual Codex-triggerable entry point if practical.

Deliverables:

1. Inspect the current Open Brain repo and identify the cleanest place for integration code.
2. Propose the minimum schema or storage additions needed on the Open Brain side.
3. Implement a first pass that can ingest normalized items from Omega-memory into Open Brain.
4. Add a dry-run mode and clear logging.
5. Document required secrets, environment variables, and run flow.
6. If practical, define but do not fully implement the future reverse export shape from Open Brain for Omega-memory.

Important design rules:

- Open Brain `thoughts` should store human-meaningful summaries, not raw sync dumps.
- Raw sync payloads should go into a dedicated integration table or artifact store.
- Do not auto-close tasks in v1.
- If Omega-memory details are missing, define a clear adapter interface instead of hardcoding assumptions.

Success criteria:

- Nightly sync can run without duplicating items.
- The implementation makes source ownership explicit.
- Another agent can wire the scheduler afterward without major refactoring.
