"""
session_store.py — ذخیره‌سازی سبک متادیتای session‌های فعال روی دیسک

چرا این فایل لازمه؟
همه‌ی session‌های فعال (`_sessions`, `_link_sessions`, ...) در telegram_bot.py
به‌صورت دیکشنری‌های in-memory نگه داشته می‌شن. اگه ربات کرش کنه یا سرور
ری‌استارت بشه، همه‌ی این اطلاعات از دست می‌رن — حتی اگه خود فایل‌های
دانلودشده هنوز سالم روی دیسک باشن. کاربر باید همه‌چیز رو از اول بفرسته.

این ماژول فقط «متادیتای قابل‌ذخیره» (مسیر فایل‌ها، اسم‌ها، وضعیت ارسال،
شمارنده‌ی retry) رو در یک فایل JSON نگه می‌داره — نه خود آبجکت‌های تلگرام
(مثل Message) که اصلاً قابل serialize نیستن. با هر تغییر در یک session،
telegram_bot.py این فایل رو به‌روزرسانی می‌کنه؛ در استارت‌آپ بعدی، اگه
فایل‌های دانلودشده هنوز روی دیسک باشن، session بازیابی و به کاربر اطلاع
داده می‌شه که می‌تونه ادامه بده؛ در غیر این صورت پاک می‌شه.

⚠️ این یک persistence کامل و تراکنشی نیست (مثل یک دیتابیس واقعی)؛ صرفاً
best-effort است — هدف جلوگیری از گم‌شدن کامل کار کاربر در ری‌استارت‌های
معمولی است، نه تضمین صددرصدی در برابر هر نوع crash.
"""

import os
import json
import tempfile
import logging

logger = logging.getLogger(__name__)

from config import BASE_DIR, DOWNLOAD_DIR

SESSIONS_FILE = os.path.join(BASE_DIR, "active_sessions.json")

# کلیدهایی از یک session که واقعاً قابل serialize و بازیابی هستن.
# مواردی مثل "pending_forwards" (لیستی از آبجکت Message تلگرام) و
# "collecting_forwards" عمداً کنار گذاشته می‌شن چون یا قابل ذخیره نیستن یا
# فقط برای یک پنجره‌ی چند ثانیه‌ای (FORWARD_COLLECT_SECONDS) معتبرن که با
# ری‌استارت ربات دیگه معنی نداره.
_PERSISTABLE_KEYS = {
    "files", "waiting", "safe_mode", "zip_only", "password", "pw_fixed", "caption",
    "incomplete", "start_from", "sent", "retries", "part_files",
}


def _serialize_session(session: dict) -> dict:
    return {k: v for k, v in session.items() if k in _PERSISTABLE_KEYS}


def load_all() -> dict:
    """
    محتوای فایل ذخیره‌شده رو می‌خونه. اگه فایل نبود یا خراب بود (مثلاً به‌خاطر
    قطع برق وسط نوشتن)، یک دیکشنری خالی برمی‌گردونه تا ربات به‌جای کرش کردن
    در استارت‌آپ، صرفاً بدون session‌های قدیمی شروع بشه.
    """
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
    """
    همه‌ی session‌های فعال رو (نسخه‌ی قابل‌serialize‌شون) با نوشتن اتمیک
    (نوشتن در یک فایل موقت و rename) ذخیره می‌کنه، تا اگه دقیقاً وسط نوشتن
    ربات crash کنه، فایل قبلی خراب نشه (rename در سطح فایل‌سیستم اتمیکه).
    """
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
    """فایل ذخیره‌شده رو پاک می‌کنه (مثلاً وقتی همه‌ی session‌ها خالی شدن)."""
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
