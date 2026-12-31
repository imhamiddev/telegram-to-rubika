"""Offline regression checks. No live Telegram or Rubika credentials."""
import asyncio
import logging
import os
import shutil
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

import downloader
import telegram_bot as bot
from main import PrivateFormatter


@pytest.fixture
def folder(tmp_path, monkeypatch):
    path = tmp_path / "custom"
    path.mkdir()
    for module in (bot, downloader, bot.session_store):
        monkeypatch.setattr(module, "DOWNLOAD_DIR", str(path))
    monkeypatch.setattr(bot.session_store, "SESSIONS_FILE", str(tmp_path / "state.json"))
    monkeypatch.setattr(bot, "ALLOWED_USER_ID", 7)
    for key in ("_sessions", "_link_sessions", "_jobs", "_busy", "_cancel_flags", "_forward_timers"):
        monkeypatch.setattr(bot, key, {})
    for fn in ("log_download", "log_send", "log_archive"):
        monkeypatch.setattr(bot, fn, lambda *args: None)
    return path


def queue(path):
    path.write_bytes(b"original")
    bot._sessions["7"] = {"files": [{"path": str(path), "name": path.name}]}
    return bot._sessions["7"]["files"]


def query(data=""):
    return SimpleNamespace(data=data, from_user=SimpleNamespace(id=7),
                           answer=AsyncMock(), edit_message_text=AsyncMock())


def test_private_formatter(monkeypatch):
    import config
    monkeypatch.setattr(config, "TELEGRAM_TOKEN", "bot-private")
    record = logging.LogRecord("test", logging.ERROR, "", 0, "failed %s bot-private",
                               ("https://example.com/x?secret=1",), None)
    assert PrivateFormatter().format(record) == "failed [url] [private]"


async def test_link_error_is_private(folder, monkeypatch, caplog):
    secret = "https://example.org/page?secret=hidden"
    status = AsyncMock()
    msg = SimpleNamespace(reply_text=AsyncMock(return_value=status))
    monkeypatch.setattr(bot, "get_video_info", AsyncMock(side_effect=ValueError(secret)))
    await bot.handle_link_download("7", secret, msg, None)
    assert "hidden" not in caplog.text + str(status.edit_text.call_args_list) + str(msg.reply_text.call_args)


def test_recovery_excludes_other_files_and_symlinks(folder):
    outside = folder.parent / "private"
    outside.write_text("private")
    link = folder / "alias"
    link.symlink_to(outside)
    valid = folder / "ok"
    files = queue(valid)
    files.extend({"name": p.name, "path": str(p)} for p in (outside, link))
    bot._persist_sessions()
    state = bot.session_store.recover_sessions()["7"]
    assert state["files"] == files[:1]
    bot._sessions["7"] = state
    bot.cleanup_session("7")
    assert outside.exists() and link.is_symlink() and not valid.exists()


async def test_missing_part_blocks_resume_across_restarts(folder, monkeypatch):
    parts = [folder / f"bundle.7z.00{i}" for i in (2, 3, 4)]
    for path in parts:
        path.write_bytes(b"part")
    bot._sessions["7"] = dict(sent=1, files=[], part_files=list(map(str, parts)), zip_only=True)
    bot._persist_sessions()
    parts[1].unlink()
    for _ in range(2):
        bot._sessions.update(bot.session_store.recover_sessions())
        assert bot._sessions["7"]["incomplete"]
    sender = AsyncMock()
    monkeypatch.setattr(bot, "_send_to_rubika", sender)
    await bot.do_send("7", False, query(), [], "")
    sender.assert_not_called()
    assert parts[0].exists() and parts[2].exists()


@pytest.mark.parametrize("stage", ["create", "verify", "persist"])
async def test_archive_failure_keeps_original(folder, monkeypatch, stage):
    original = folder / "original"
    files = queue(original)
    monkeypatch.setattr(bot, "SEVENZIP_BIN", "fake")

    class Command:
        def __init__(self, args, **kwargs):
            if args[1] == "a":
                (folder / "bundle_7.7z").write_bytes(b"partial")
            self.returncode = int((stage, args[1]) in {("create", "a"), ("verify", "t")})

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def poll(self):
            return self.returncode

    monkeypatch.setattr(bot.subprocess, "Popen", Command)
    if stage == "persist":
        monkeypatch.setattr(bot, "_persist_sessions", lambda: False)
    sender = AsyncMock()
    monkeypatch.setattr(bot, "_send_to_rubika", sender)
    await bot.do_send("7", False, query(), files, "", zip_only=True)
    sender.assert_not_called()
    assert list(folder.iterdir()) == [original]
    assert bot._sessions["7"]["files"] == files


async def test_old_cancel_does_not_touch_new_session(folder):
    queue(folder / "file")
    old = bot._ticket("7")
    bot._ticket("7", renew=True)
    for data in ("cancel:7", f"cancel:{old}", f"send_normal:{old}"):
        q = query(data)
        await bot.handle_callback(SimpleNamespace(callback_query=q), None)
        assert "منقضی" in q.answer.call_args.args[0]
    assert (folder / "file").exists()


async def test_cancel_waits_for_cleanup_and_blocks_second_job(folder):
    started = asyncio.Event()
    stopped = asyncio.Event()

    async def operation():
        try:
            started.set()
            await asyncio.sleep(60)
        finally:
            await asyncio.sleep(0)
            stopped.set()

    task = asyncio.create_task(bot._run_job("7", operation))
    await started.wait()
    other = AsyncMock()
    await bot._run_job("7", other)
    other.assert_not_called()
    await bot._stop_job("7")
    assert stopped.is_set()
    await task
    assert not bot._occupied("7")


async def test_rubika_retry_reopens_client_and_preserves_delay(folder, monkeypatch):
    files = queue(folder / "file")
    opened = []

    class Client:
        def __init__(self, name):
            opened.append(self)

        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            pass

        async def send_document(self, *args, **kwargs):
            if len(opened) == 1:
                raise RuntimeError("temporary")

    pause = AsyncMock()
    monkeypatch.setattr(bot, "Client", Client)
    monkeypatch.setattr(bot, "_sleep_with_cancel", pause)
    assert bot.MAX_AUTO_RETRY == 15
    await bot.do_send("7", False, query(), files, "")
    pause.assert_awaited_once_with("7", 30)
    assert len(opened) == 2 and not bot._sessions


@pytest.mark.skipif(not shutil.which("wget"), reason="requires wget")
async def test_real_direct_download_preserves_same_name_files(folder, monkeypatch):
    monkeypatch.setenv("no_proxy", "127.0.0.1")
    requests = []

    async def respond(reader, writer):
        requests.append(await reader.readuntil(b"\r\n\r\n"))
        writer.write(b"HTTP/1.1 200 OK\r\nContent-Length: 1\r\n\r\n" + str(len(requests)).encode())
        await writer.drain()
        writer.close()

    async with await asyncio.start_server(respond, "127.0.0.1", 0) as server:
        port = server.sockets[0].getsockname()[1]
        url = f"http://127.0.0.1:{port}/file.zip?key=example"
        paths = [await downloader.download_direct_link("7", url) for _ in range(2)]
    assert all(b"GET /file.zip?key=example " in req for req in requests)
    assert [Path(p).read_bytes() for p in paths] == [b"1", b"2"]


@pytest.mark.skipif(os.name != "posix", reason="POSIX test helper")
async def test_cancel_archive_stops_worker_before_returning(folder, monkeypatch):
    helper = folder.parent / "fake-archive"
    helper.write_text("#!/bin/sh\nfor arg do case $arg in *.7z) echo partial > \"$arg\";; esac; done\nexec sleep 30\n")
    helper.chmod(0o700)
    monkeypatch.setattr(bot, "SEVENZIP_BIN", str(helper))
    files = queue(folder / "original")
    job = asyncio.create_task(bot._run_job("7", bot.do_send, "7", False, query(), files, "", True))
    for _ in range(100):
        if (folder / "bundle_7.7z").exists():
            break
        await asyncio.sleep(0.02)
    assert (folder / "bundle_7.7z").exists()
    await asyncio.wait_for(bot._stop_job("7"), timeout=3)
    await job
    assert not list(folder.iterdir())
    assert "7" not in bot._sessions


async def test_valid_menu_flow_and_stale_button(folder, monkeypatch):
    queue(folder / "file")
    done = bot.more_keyboard("7").inline_keyboard[0][1].callback_data
    callback = query(done)
    await bot.handle_callback(SimpleNamespace(callback_query=callback), None)
    menu = callback.edit_message_text.call_args.kwargs["reply_markup"]
    send = menu.inline_keyboard[0][0].callback_data
    assert len(send.encode()) <= 64
    sender = AsyncMock()
    monkeypatch.setattr(bot, "_send_to_rubika", sender)
    await bot.handle_callback(SimpleNamespace(callback_query=query(send)), None)
    await bot.handle_callback(SimpleNamespace(callback_query=query(send)), None)
    sender.assert_awaited_once()
    assert not bot._sessions


async def test_stalled_process_cleanup(folder, monkeypatch):
    async def idle():
        raise asyncio.TimeoutError()

    proc = SimpleNamespace(stdout=SimpleNamespace(readline=idle))
    monkeypatch.setattr(downloader, "IDLE_SECONDS", 0)
    with pytest.raises(downloader.DownloadUserError):
        async for _ in downloader._output_lines(proc, lambda: [], None):
            pytest.fail("no output expected")
