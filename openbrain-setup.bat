@echo off
REM Open Brain Claude Code Session Logger - Setup Script
REM Run this in PowerShell or CMD to create the project structure

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python not found. Install Python 3.11+ first.
    exit /b 1
)

REM Create directories
echo Creating directory structure...
mkdir %USERPROFILE%\code\openbrain
cd /d %USERPROFILE%\code\openbrain
mkdir src logs config

REM Create files (copy-paste content below into each file)
echo Downloading project files...

REM CLAUDE.md
(
echo # Open Brain Claude Code Session Logger
echo.
echo **Purpose**: Auto-capture Claude Code session summaries across devices.
echo **Status**: PLANNING PHASE (waiting Python implementation^)
echo.
echo **Tech**: Python 3.11+, SQLite FTS5, Haiku summarization, Open Brain MCP
echo.
echo **Flow**: ~/.claude/projects/ -^> collector -^> summarizer -^> exporter -^> Open Brain
echo.
echo **Cost**: ^<$1/month (Haiku only^)
echo **Privacy**: Metadata only, no raw chats to Anthropic
echo.
echo ## Next Steps:
echo 1. Copy src/*.py files from project README
echo 2. Install: pip install -r requirements.txt
echo 3. Test: python src/scheduler.py --test
echo 4. Configure: Edit config/devices.json with Tailscale IPs
echo 5. Schedule: Windows Task Scheduler (see README^)
) > CLAUDE.md

REM requirements.txt
(
echo anthropic^>=0.28.0
echo apscheduler^>=3.10.4
echo requests^>=2.31.0
echo pydantic^>=2.0.0
echo python-dotenv^>=1.0.0
) > requirements.txt

REM config/devices.json
(
echo {
echo   "devices": [
echo     {
echo       "name": "JON2026ASPIRE",
echo       "host": "100.65.x.x",
echo       "projects_path": "C:\\Users\\jjcho\\.claude\\projects",
echo       "os": "windows",
echo       "enabled": true
echo     }
echo   ],
echo   "export": {
echo     "openbrain_api_url": "https://ndcwehraiwlhlxjgoykp.supabase.co/functions/v1/open-brain-mcp",
echo     "batch_size": 50,
echo     "weekly_schedule": "Sunday 22:00"
echo   },
echo   "storage": {
echo     "db_path": "./logs/sessions.db",
echo     "retention_days": 365
echo   }
echo }
) > config\devices.json

echo.
echo ✅ Open Brain project structure created at:
echo    %USERPROFILE%\code\openbrain\
echo.
echo Next: Copy Python source files from project README into src/
echo Then: pip install -r requirements.txt
echo.
pause
