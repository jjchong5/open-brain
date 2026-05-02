# Handoff Prompt: Daily Omega-memory Backup

Implement a reliable daily backup workflow for Omega-memory local state, especially `omega.db`, so recent coding memory is not stranded on one machine.

Requirements:

1. Identify the exact Omega-memory files that must be backed up:
   - `omega.db`
   - any WAL or SHM files if SQLite journaling requires them
   - any sidecar config or export files needed for restore
2. Produce a first version that runs daily without depending on Codex or Claude being open.
3. Copy backups to a cloud-synced target such as Google Drive or OneDrive.
4. Log success or failure clearly.
5. Keep a simple retention policy such as the most recent 7-14 daily copies.
6. Document restore steps.

Design guidance:

- Prefer a simple script plus OS scheduler.
- If Omega-memory is inside WSL, make sure file-consistency is handled correctly during backup.
- Do not rely on report-generation success for backups to happen.
- If the backup target is a synced folder, write to a staging filename first and rename after success.

Success criteria:

- A daily backup artifact is created consistently.
- Restore instructions are tested or clearly documented.
- Backup and sync workflows can fail independently.
