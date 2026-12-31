import logging
import re
import config
from telegram_bot import run_telegram_bot
from stats import init_db

class PrivateFormatter(logging.Formatter):
    """Redact even third-party messages and formatted tracebacks."""
    def format(self, record):
        text = super().format(record)
        text = re.sub(r"(?i)\b(?:https?|socks5h?)://\S+", "[url]", text)
        for secret in (config.TELEGRAM_TOKEN, config.TELEGRAM_API_HASH, config.TELEGRAM_PHONE,
                       config.ARCHIVE_PASSWORD, config.PROXY, config.COOKIES_FILE):
            if secret:
                text = text.replace(secret, "[private]")
        return text


def configure_logging():
    logging.basicConfig(
        level=logging.INFO,
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler("bot.log", encoding="utf-8"),
        ],
    )
    for handler in logging.getLogger().handlers:
        handler.setFormatter(PrivateFormatter("%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"))
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("telegram").setLevel(logging.WARNING)


if __name__ == "__main__":
    configure_logging()
    init_db()
    run_telegram_bot()
