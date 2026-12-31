"""Provide shared fixtures and mocks for missing dependencies."""

import os
import sys
import types
import importlib
import tempfile

# Allow tests to import the bot modules directly.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


def _install_mock(module_name: str, builder):
    """Install a mock if the dependency cannot be imported."""
    try:
        importlib.import_module(module_name)
    except ImportError:
        sys.modules[module_name] = builder()


class _FlexibleMock:
    """Accept Telegram button arguments when the library is absent."""
    def __init__(self, *args, **kwargs):
        self.args = args
        self.kwargs = kwargs

    def __repr__(self):
        return f"{self.__class__.__name__}(args={self.args!r}, kwargs={self.kwargs!r})"


def _build_telegram_mock():
    mod = types.ModuleType("telegram")
    for name in ["Update", "InlineKeyboardButton", "InlineKeyboardMarkup",
                 "ReplyKeyboardMarkup", "KeyboardButton", "ReactionTypeEmoji"]:
        setattr(mod, name, type(name, (_FlexibleMock,), {}))
    return mod


def _build_telegram_ext_mock():
    mod = types.ModuleType("telegram.ext")

    class _FakeAppBuilder:
        def token(self, t):
            return self

        def post_init(self, cb):
            self._post_init = cb
            return self

        def build(self):
            app = types.SimpleNamespace()
            app.post_init_cb = getattr(self, "_post_init", None)
            app.add_handler = lambda *a, **k: None

            async def _fake_send_message(**k):
                return None
            app.bot = types.SimpleNamespace(send_message=_fake_send_message)
            app.run_polling = lambda *a, **k: None
            return app

    mod.ApplicationBuilder = _FakeAppBuilder
    for name in ["MessageHandler", "CallbackQueryHandler", "CommandHandler"]:
        setattr(mod, name, type(name, (), {}))
    mod.filters = types.SimpleNamespace(
        Document=types.SimpleNamespace(ALL=None),
        VIDEO=None, AUDIO=None, PHOTO=None, VOICE=None,
        TEXT=None, COMMAND=None,
    )
    mod.ContextTypes = types.SimpleNamespace(DEFAULT_TYPE=None)
    return mod


def _build_rubpy_mock():
    mod = types.ModuleType("rubpy")
    mod.Client = type("Client", (), {})
    return mod


def _build_pyrogram_mock():
    mod = types.ModuleType("pyrogram")
    mod.Client = type("Client", (), {})
    return mod


def _build_jdatetime_mock():
    mod = types.ModuleType("jdatetime")

    class _FakeDatetime:
        @staticmethod
        def now():
            return types.SimpleNamespace(year=1404, month=7, day=4, hour=12, minute=30)

    mod.datetime = _FakeDatetime
    return mod


def _build_pyzipper_mock():
    mod = types.ModuleType("pyzipper")
    mod.AESZipFile = type("AESZipFile", (), {})
    mod.ZIP_DEFLATED = 8
    mod.WZ_AES = 99
    return mod


_install_mock("telegram", _build_telegram_mock)
_install_mock("telegram.ext", _build_telegram_ext_mock)
_install_mock("rubpy", _build_rubpy_mock)
_install_mock("pyrogram", _build_pyrogram_mock)
_install_mock("jdatetime", _build_jdatetime_mock)
_install_mock("pyzipper", _build_pyzipper_mock)


# Keep the test helpers importable without pytest.
try:
    import pytest

    @pytest.fixture
    def isolated_env(tmp_path, monkeypatch):
        """Set up isolated environment values for a test."""
        monkeypatch.setenv("DOWNLOAD_DIR", str(tmp_path / "downloads"))
        monkeypatch.setenv("ALLOWED_USER_ID", "12345")
        monkeypatch.setenv("TELEGRAM_TOKEN", "fake-token")
        monkeypatch.setenv("MAX_SIZE_MB", "2000")
        return tmp_path

except ImportError:
    pass
