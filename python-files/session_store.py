"""Store and recover transfer metadata on disk."""

import os
import json
import tempfile
import logging

logger = logging.getLogger(__name__)

from config import BASE_DIR, DOWNLOAD_DIR

SESSIONS_FILE = os.path.join(BASE_DIR, "active_sessions.json")

# Persist recoverable fields and omit transient Telegram objects.
_PERSISTABLE_KEYS = {
    "files", "waiting", "safe_mode", "zip_only", "password", "pw_fixed", "caption",
    "incomplete", "start_from", "sent", "retries", "part_files",
}


def _serialize_session(session: dict) -> dict:
    return {k: v for k, v in session.items() if k in _PERSISTABLE_KEYS}


def load_all() -> dict:
    """Read stored sessions or return an empty mapping."""
    if not os.path.exists(SESSIONS_FILE):
        return {}
    try:
        with open(SESSIONS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except (ValueError, OSError, RecursionError):
        logger.warning("فایل active_sessions.json خراب یا غیرقابل‌خواندنه؛ نادیده گرفته شد.")
        return {}


def save_all(sessions: dict):
    """Atomically save recoverable session metadata."""
    tmp_path = None
    try:
        data = {uid: _serialize_session(s) for uid, s in sessions.items()}
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", delete=False,
                                         dir=os.path.dirname(SESSIONS_FILE),
                                         prefix="active_sessions.json.") as f:
            tmp_path = f.name
            json.dump(data, f, ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, SESSIONS_FILE)
        return True
    except (OSError, TypeError, ValueError):
        logger.error("ذخیره وضعیت ناموفق بود")
        if tmp_path:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
        return False


def clear():
    """Remove the recovery file."""
    try:
        if os.path.exists(SESSIONS_FILE):
            os.remove(SESSIONS_FILE)
    except OSError:
        logger.exception("حذف active_sessions.json ناموفق بود")


def safe_file(path, directory):
    """Only regular files immediately inside this bot's configured download directory."""
    if not isinstance(path, str) or not path or "\x00" in path:
        return False
    try:
        return (not os.path.islink(path) and os.path.isfile(path)
                and os.path.dirname(os.path.realpath(path)) == os.path.realpath(directory))
    except (OSError, ValueError):
        return False


def recover_sessions():
    recovered = {}
    raw = load_all()
    for uid, session in raw.items():
        if not uid.isdecimal() or not isinstance(session, dict):
            continue
        session = _serialize_session(session)
        files = session.get("files", [])
        parts = session.get("part_files", [])
        if not isinstance(files, list) or not isinstance(parts, list):
            continue
        valid = [f for f in files if isinstance(f, dict) and isinstance(f.get("name"), str)
                 and safe_file(f.get("path"), DOWNLOAD_DIR)]
        remaining = [p for p in parts if safe_file(p, DOWNLOAD_DIR)]
        if parts:
            # Never renumber a split archive after losing a volume.
            session["part_files"] = remaining
            if len(remaining) != len(parts) or not (session.get("safe_mode") or session.get("zip_only")):
                session["incomplete"] = True
        elif not valid and not session.get("incomplete"):
            continue
        session["files"] = valid
        retries = session.get("retries", {})
        session["retries"] = {p: n for p, n in retries.items() if type(n) is int and n >= 0} if isinstance(retries, dict) else {}
        if not isinstance(session.get("sent", 0), int) or session.get("sent", 0) < 0:
            session["incomplete"] = True
        recovered[uid] = session
    if recovered:
        save_all(recovered)
    elif raw:
        clear()
    return recovered
