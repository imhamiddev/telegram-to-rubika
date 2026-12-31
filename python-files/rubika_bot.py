"""Shared helpers for captions, filenames, passwords, and cleanup."""
import os
import secrets
import string

import jdatetime

PART_SIZE_MB = 95          # Volume size in MiB.
SPLIT_THRESHOLD_MB = 100   # Split threshold in MiB.


def get_shamsi_caption():
    now = jdatetime.datetime.now()
    return f"{now.year}/{now.month:02d}/{now.day:02d} - {now.hour:02d}:{now.minute:02d}"


def generate_password(length=14):
    # Use alphanumeric passwords for compatibility.
    chars = string.ascii_letters + string.digits
    return ''.join(secrets.choice(chars) for _ in range(length))


def random_filename(original_filename):
    ext = os.path.splitext(original_filename)[1]
    return secrets.token_hex(10) + ext


def cleanup(*paths):
    for p in paths:
        try:
            if p and os.path.exists(p):
                os.remove(p)
        except Exception:
            pass
