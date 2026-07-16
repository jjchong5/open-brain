#!/usr/bin/env python3
"""
Exporter: Push summarized sessions to Open Brain MCP.
"""

import sqlite3
from datetime import datetime
from typing import Optional

class SessionExporter:
    def __init__(self, db_path: str = "./logs/sessions.db", api_url: Optional[str] = None):
        self.db_path = db_path
        self.api_url = api_url or "https://ndcwehraiwlhlxjgoykp.supabase.co/functions/v1/open-brain-mcp"

    def get_ready_for_export(self, limit: int = 50) -> list:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT * FROM sessions WHERE status = 'summarized' AND exported_at IS NULL
            ORDER BY date DESC LIMIT ?
        """, (limit,)).fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def format_for_openbrain(self, session: dict) -> dict:
        return {
            "type": "claude_code_session",
            "date": session["date"],
            "device": session["device"],
            "project": session["project"],
            "model": session["model"],
            "tokens_used": session["tokens_input"] + session["tokens_output"],
            "turns": session["turns"],
            "task": session["task_summary"],
            "metadata": {
                "session_id": session["session_id"],
                "input_tokens": session["tokens_input"],
                "output_tokens": session["tokens_output"],
            }
        }

    def push_batch(self, sessions: list) -> bool:
        print(f"📤 Pushing {len(sessions)} sessions to Open Brain...")
        for session in sessions:
            formatted = self.format_for_openbrain(session)
            print(f"  → {formatted['date']} | {formatted['device']} | {formatted['tokens_used']} tokens")
        # TODO: Uncomment for actual API push
        # import requests
        # response = requests.post(self.api_url, json={"thoughts": [self.format_for_openbrain(s) for s in sessions]})
        return True

    def mark_exported(self, session_ids: list):
        conn = sqlite3.connect(self.db_path)
        now = datetime.utcnow().isoformat()
        for session_id in session_ids:
            conn.execute("UPDATE sessions SET exported_at = ? WHERE session_id = ?", (now, session_id))
        conn.commit()
        conn.close()
        print(f"✅ Marked {len(session_ids)} as exported")

    def run(self):
        ready = self.get_ready_for_export()
        if not ready:
            print("✅ No sessions ready for export")
            return
        success = self.push_batch(ready)
        if success:
            session_ids = [s["session_id"] for s in ready]
            self.mark_exported(session_ids)

if __name__ == "__main__":
    exporter = SessionExporter()
    exporter.run()
