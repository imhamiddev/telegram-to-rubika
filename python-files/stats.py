import threading
import sqlite3
import os
import time
import asyncio
import logging

logger = logging.getLogger(__name__)

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bot_stats.db")

# Share one SQLite connection across threads under a lock.
_con = sqlite3.connect(DB_PATH, check_same_thread=False)
_con.execute("PRAGMA journal_mode=WAL")
_con.execute("PRAGMA synchronous=NORMAL")

_db_initialized = False
_db_lock = threading.RLock()

def init_db():
    """Create the events table and its index if needed."""
    global _db_initialized
    with _db_lock, _con:
        _con.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                ts        REAL    NOT NULL,
                event     TEXT    NOT NULL,
                size_mb   REAL    DEFAULT 0,
                count     INTEGER DEFAULT 1
            )
        """)
        # Index event types and time ranges for stats queries.
        _con.execute("""
            CREATE INDEX IF NOT EXISTS idx_events_event_ts
            ON events (event, ts)
        """)
    _db_initialized = True


def _ensure_db():
    if not _db_initialized:
        init_db()



def log_download(size_mb: float):
    """Record a download."""
    _ensure_db()
    try:
        with _db_lock, _con:
            _con.execute("INSERT INTO events (ts, event, size_mb) VALUES (?, 'download', ?)",
                         (time.time(), size_mb))
    except sqlite3.Error:
        logger.exception("ثبت آمار دانلود ناموفق بود")

def log_send(size_mb: float):
    """Record a Rubika upload."""
    _ensure_db()
    try:
        with _db_lock, _con:
            _con.execute("INSERT INTO events (ts, event, size_mb) VALUES (?, 'send', ?)",
                         (time.time(), size_mb))
    except sqlite3.Error:
        logger.exception("ثبت آمار ارسال ناموفق بود")

def log_archive(size_mb: float, parts: int = 1):
    """Record an archive and its volume count."""
    _ensure_db()
    try:
        with _db_lock, _con:
            _con.execute("INSERT INTO events (ts, event, size_mb, count) VALUES (?, 'archive', ?, ?)",
                         (time.time(), size_mb, parts))
    except sqlite3.Error:
        logger.exception("ثبت آمار آرشیو ناموفق بود")


# Run SQLite calls in the executor for async callers.

async def log_download_async(size_mb: float):
    await asyncio.get_running_loop().run_in_executor(None, log_download, size_mb)

async def log_send_async(size_mb: float):
    await asyncio.get_running_loop().run_in_executor(None, log_send, size_mb)

async def log_archive_async(size_mb: float, parts: int = 1):
    await asyncio.get_running_loop().run_in_executor(None, log_archive, size_mb, parts)



def _since(days: int) -> float:
    return time.time() - days * 86400

def get_stats(days: int) -> dict:
    with _db_lock:
        return _read_stats(days)


def _read_stats(days: int) -> dict:
    _ensure_db()
    since = _since(days)

    def q(event, col="size_mb"):
        row = _con.execute(
            f"SELECT COUNT(*), SUM({col}) FROM events WHERE event=? AND ts>=?",
            (event, since)
        ).fetchone()
        return (row[0] or 0, row[1] or 0.0)

    dl_cnt,  dl_mb   = q("download")
    snd_cnt, snd_mb  = q("send")
    arc_cnt, arc_mb  = q("archive")
    arc_parts        = _con.execute(
        "SELECT SUM(count) FROM events WHERE event='archive' AND ts>=?", (since,)
    ).fetchone()[0] or 0

    return {
        "download":  {"count": dl_cnt,  "gb": dl_mb  / 1024},
        "send":      {"count": snd_cnt, "gb": snd_mb  / 1024},
        "archive":   {"count": arc_cnt, "gb": arc_mb  / 1024, "parts": arc_parts},
    }

def format_stats_text() -> str:
    lines = ["📊 آمار ربات\n" + "─" * 22]

    for days, label in [(1, "امروز"), (7, "۷ روز گذشته"), (30, "۳۰ روز گذشته")]:
        s = get_stats(days)
        dl  = s["download"]
        snd = s["send"]
        arc = s["archive"]
        lines.append(
            f"\n📅 {label}:\n"
            f"  ⬇️ دانلود:  {dl['count']} فایل — {dl['gb']:.2f} GB\n"
            f"  📤 ارسال:   {snd['count']} فایل — {snd['gb']:.2f} GB\n"
            f"  🗜 آرشیو:   {arc['count']} بار — {arc['parts']} پارت"
        )

    return "\n".join(lines)
