#!/usr/bin/env python3
"""
Scheduler: Weekly pipeline orchestrator using APScheduler.
Flow: collector → summarizer → exporter
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
import logging
from datetime import datetime

from collector import SessionCollector
from summarizer import SessionSummarizer
from exporter import SessionExporter

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def run_pipeline():
    logger.info("=" * 60)
    logger.info(f"🚀 Starting pipeline at {datetime.now().isoformat()}")
    logger.info("=" * 60)
    
    try:
        logger.info("Step 1: Collecting sessions...")
        collector = SessionCollector()
        local_sessions = collector.collect_from_local(device_name="JON2026ASPIRE")
        collector.save_to_db(local_sessions)
        
        logger.info("Step 2: Generating summaries...")
        summarizer = SessionSummarizer()
        summarizer.run()
        
        logger.info("Step 3: Exporting to Open Brain...")
        exporter = SessionExporter()
        exporter.run()
        
        logger.info("✅ Pipeline complete")
    except Exception as e:
        logger.error(f"❌ Pipeline failed: {e}", exc_info=True)


def start_scheduler(run_now: bool = False):
    scheduler = BackgroundScheduler()
    job = scheduler.add_job(
        run_pipeline,
        trigger=CronTrigger(day_of_week='sun', hour=22, minute=0),
        id='openbrain_pipeline',
        name='OpenBrain Session Pipeline',
        replace_existing=True
    )
    
    logger.info(f"📅 Scheduled: {job}")
    logger.info(f"⏰ Next run: {job.next_run_time}")
    scheduler.start()
    
    if run_now:
        logger.info("Running pipeline immediately...")
        run_pipeline()
    
    try:
        scheduler.print_jobs()
        while True:
            import time
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Shutting down...")
        scheduler.shutdown()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-now", action="store_true", help="Run immediately")
    parser.add_argument("--test", action="store_true", help="One-shot mode")
    args = parser.parse_args()
    
    if args.test:
        run_pipeline()
    else:
        start_scheduler(run_now=args.run_now)
