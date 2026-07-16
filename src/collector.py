#!/usr/bin/env python3
"""
Collector: Extract session metadata from ~/.claude/projects/ JSONL files.
Reads Claude Code session logs and extracts metadata for SQLite storage.
"""

import json
import sqlite3
from pathlib import Path
from datetime import datetime
from dataclasses import dataclass
from typing import Optional

@dataclass
class SessionMetadata:
    session_id: str
    date: str
    device: str
    project: str
    model: str
    tokens_input: int
    tokens_output: int
    turns: int
    task_summary: Optional[str] = None
    status: str = "pending"
    exported_at: Optional[str] = None

class SessionCollector:
    def __init__(self, db_path: str = "./logs/sessions.db"):
        self.db_path = db_path
        self.claude_projects_dir = Path.home() / ".claude" / "projects"
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                date TEXT,
                device TEXT,
                project TEXT,
                model TEXT,
                tokens_input INTEGER,
                tokens_output INTEGER,
                turns INTEGER,
                task_summary TEXT,
                status TEXT,
                exported_at TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE VIRTUAL TABLE IF NOT EXISTS sessions_fts USING fts5(
                task_summary, project, content=sessions, content_rowid=rowid
            )
        """)
        conn.commit()
        conn.close()

    def collect_from_local(self, device_name: str = "LOCAL") -> list:
        sessions = []
        if not self.claude_projects_dir.exists():
            print(f"⚠️  {self.claude_projects_dir} not found")
            return sessions

        for jsonl_file in self.claude_projects_dir.glob("**/*.jsonl"):
            try:
                metadata = self._parse_jsonl(jsonl_file, device_name)
                if metadata:
                    sessions.append(metadata)
            except Exception as e:
                print(f"❌ Error parsing {jsonl_file}: {e}")

        return sessions

    def _parse_jsonl(self, jsonl_path: Path, device_name: str) -> Optional[SessionMetadata]:
        input_tokens = 0
        output_tokens = 0
        turns = 0
        model = "unknown"
        first_timestamp = None

        try:
            with open(jsonl_path, "r", encoding="utf-8") as f:
                for line in f:
                    if not line.strip():
                        continue
                    entry = json.loads(line)

                    if "model" in entry:
                        model = entry["model"]
                    if "input_tokens" in entry:
                        input_tokens += entry["input_tokens"]
                    if "output_tokens" in entry:
                        output_tokens += entry["output_tokens"]
                    if "type" in entry and entry["type"] in ["message", "user", "assistant"]:
                        turns += 1
                    if "timestamp" in entry and not first_timestamp:
                        first_timestamp = entry["timestamp"]
                    elif "created_at" in entry and not first_timestamp:
                        first_timestamp = entry["created_at"]

            if first_timestamp:
                if isinstance(first_timestamp, str) and len(first_timestamp) >= 10:
                    date = first_timestamp[:10]
                else:
                    date = datetime.now().strftime("%Y-%m-%d")
            else:
                date = datetime.fromtimestamp(jsonl_path.stat().st_mtime).strftime("%Y-%m-%d")

            return SessionMetadata(
                session_id=jsonl_path.stem,
                date=date,
                device=device_name,
                project=jsonl_path.parent.name,
                model=model,
                tokens_input=input_tokens,
                tokens_output=output_tokens,
                turns=turns // 2 if turns > 0 else 0,
            )
        except Exception as e:
            print(f"❌ Parse error: {e}")
            return None

    def save_to_db(self, sessions: list):
        conn = sqlite3.connect(self.db_path)
        for session in sessions:
            conn.execute("""
                INSERT OR REPLACE INTO sessions VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
            """, (session.session_id, session.date, session.device, session.project, session.model,
                  session.tokens_input, session.tokens_output, session.turns, session.task_summary,
                  session.status, session.exported_at))
        conn.commit()
        conn.close()
        print(f"✅ Saved {len(sessions)} sessions")

if __name__ == "__main__":
    collector = SessionCollector()
    local_sessions = collector.collect_from_local(device_name="JON2026ASPIRE")
    print(f"📊 Found {len(local_sessions)} sessions")
    collector.save_to_db(local_sessions)
