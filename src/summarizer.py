#!/usr/bin/env python3
"""
Summarizer: Use Claude Haiku to generate brief task summaries.
Cost: ~5 tokens per summary × 1000 sessions/month = <$0.01/month
"""

import json
import sqlite3
from pathlib import Path

class SessionSummarizer:
    def __init__(self, db_path: str = "./logs/sessions.db", batch_size: int = 10):
        self.db_path = db_path
        self.batch_size = batch_size
        self.claude_projects_dir = Path.home() / ".claude" / "projects"

    def get_pending_sessions(self) -> list:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT * FROM sessions WHERE status = 'pending' AND task_summary IS NULL
            ORDER BY date DESC LIMIT ?
        """, (self.batch_size,)).fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def extract_raw_chat_context(self, session_id: str, max_lines: int = 50) -> str:
        jsonl_path = self.claude_projects_dir / f"{session_id}.jsonl"
        if not jsonl_path.exists():
            return "[Session file not found]"

        lines = []
        try:
            with open(jsonl_path, "r", encoding="utf-8") as f:
                for line_raw in f:
                    if not line_raw.strip():
                        continue
                    entry = json.loads(line_raw)
                    if "content" in entry and isinstance(entry["content"], str):
                        snippet = entry["content"][:100]
                        role = entry.get("role", "?")
                        lines.append(f"{role}: {snippet}")
            return "\n".join(lines[-max_lines:])
        except Exception as e:
            return f"[Error: {e}]"

    def summarize_batch(self, sessions: list) -> dict:
        # TODO: Implement Haiku API call
        # from anthropic import Anthropic
        # client = Anthropic()
        summaries = {}
        for session in sessions:
            placeholder = f"Work on {session['project']} ({session['model']})"
            summaries[session['session_id']] = placeholder
            print(f"  📝 {session['session_id'][:8]}... → {placeholder}")
        return summaries

    def save_summaries(self, summaries: dict):
        conn = sqlite3.connect(self.db_path)
        for session_id, summary_text in summaries.items():
            conn.execute("""
                UPDATE sessions SET task_summary = ?, status = 'summarized'
                WHERE session_id = ?
            """, (summary_text, session_id))
        conn.commit()
        conn.close()
        print(f"✅ Saved {len(summaries)} summaries")

    def run(self):
        pending = self.get_pending_sessions()
        if not pending:
            print("✅ No pending sessions")
            return
        print(f"📊 Summarizing {len(pending)} sessions...")
        summaries = self.summarize_batch(pending)
        self.save_summaries(summaries)

if __name__ == "__main__":
    summarizer = SessionSummarizer()
    summarizer.run()
