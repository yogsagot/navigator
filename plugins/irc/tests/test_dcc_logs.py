"""Logs written and read back, and DCC alone: offers read and written, files and chats over local sockets."""

from __future__ import annotations

import asyncio
import os
import threading
from datetime import datetime

import pytest

from navigator_plugin_irc import dcc, logs
from navigator_plugin_irc.dcc import Chat, Offer, Transfer
from navigator_plugin_irc.session import Line


def at(hour: int, minute: int = 0, second: int = 0, day: int = 11) -> datetime:
    return datetime(2026, 12, day, hour, minute, second).astimezone()


# -- logs -------------------------------------------------------------------------------------------


def test_log_lines_read_back_as_they_were():
    lines = [Line("#c", "message", "hello \x02all\x02", nick="bob", time=at(12, 0, 5)),
             Line("#c", "action", "waves", nick="me", time=at(12, 0, 9), own=True),
             Line("#c", "notice", "psst", nick="NickServ", time=at(12, 0, 12)),
             Line("#c", "quit", "bob has quit (bye)", time=at(12, 1)),
             Line("#c", "error", "Cannot send", time=at(12, 1, 2))]
    texts = [logs.format_line(line) for line in lines]
    assert texts == ["12:00:05 <bob> hello all", "12:00:09 * me waves", "12:00:12 -NickServ- psst",
                     "12:01:00 *** bob has quit (bye)", "12:01:02 !!! Cannot send"]
    back = [logs.parse_line(text, "2026-12-11", "#c", "me") for text in texts]
    assert [(line.kind, line.nick, line.text, line.own) for line in back] == [
        ("message", "bob", "hello all", False), ("action", "me", "waves", True), ("notice", "NickServ", "psst", False),
        ("info", "", "bob has quit (bye)", False), ("error", "", "Cannot send", False)]
    assert back[0].time == at(12, 0, 5)
    assert logs.parse_line("not a log line", "2026-12-11", "#c") is None


def test_names_are_made_safe_for_directories():
    assert logs.safe_name("#chan/../x") == "#chan_.._x" and logs.safe_name("..hidden") == "hidden"
    assert logs.safe_name("") == "_" and logs.safe_name("a:b*c") == "a_b_c"


def test_the_writer_keeps_one_file_a_day_and_tail_reads_across_days(tmp_path):
    writer = logs.LogWriter(tmp_path)
    for day in (10, 11):
        for number in range(3):
            writer.write("Test", "#c", Line("#c", "message", f"day {day} line {number}", nick="bob",
                                            time=at(9, number, day=day)))
    writer.write("Test", "", Line("", "info", "status line", time=at(9)))
    writer.close()
    folder = tmp_path / "Test" / "#c"
    assert sorted(path.name for path in folder.iterdir()) == ["2026-12-10.log", "2026-12-11.log"]
    assert (tmp_path / "Test" / "status" / "2026-12-11.log").read_text() == "09:00:00 *** status line\n"
    found = logs.tail(tmp_path, "Test", "#c", 4)
    assert [line.text for line in found] == ["day 10 line 2", "day 11 line 0", "day 11 line 1", "day 11 line 2"]
    assert logs.tail(tmp_path, "Test", "#none", 5) == []


def test_a_writer_that_can_not_write_says_so_and_goes_on(tmp_path):
    blocker = tmp_path / "Test"
    blocker.write_text("a file where the network's directory would be")
    writer = logs.LogWriter(tmp_path)
    writer.write("Test", "#c", Line("#c", "message", "x", nick="b", time=at(9)))
    writer.write("Other", "#c", Line("#c", "message", "y", nick="b", time=at(9)))
    writer.close()
    assert writer.error and (tmp_path / "Other" / "#c" / "2026-12-11.log").exists()


# -- offers -----------------------------------------------------------------------------------------


def test_offers_are_read_in_every_shape():
    assert dcc.parse_offer("bob", "SEND file.txt 2130706433 5000 12") == Offer(
        "send", "bob", "file.txt", "127.0.0.1", 5000, 12)
    assert dcc.parse_offer("bob", 'SEND "my file.txt" 127.0.0.1 5000 12') == Offer(
        "send", "bob", "my file.txt", "127.0.0.1", 5000, 12)
    passive = dcc.parse_offer("bob", "SEND f.bin 3232235777 0 99 tok1")
    assert passive is not None and passive.passive and passive.host == "192.168.1.1" and passive.token == "tok1"
    assert dcc.parse_offer("bob", "SEND x ::1 4000 5").host == "::1"
    assert dcc.parse_offer("bob", "SEND ../../etc/passwd 2130706433 5000 1").filename == "passwd"
    assert dcc.parse_offer("bob", "CHAT chat 2130706433 6000") == Offer("chat", "bob", "", "127.0.0.1", 6000)
    assert dcc.parse_offer("bob", "RESUME file.txt 5000 1024") == Offer("resume", "bob", "file.txt", "", 5000,
                                                                       0, "", 1024)
    assert dcc.parse_offer("bob", "ACCEPT file.txt 0 1024 tok1").token == "tok1"
    assert dcc.parse_offer("bob", "SEND only.txt") is None and dcc.parse_offer("bob", "NONSENSE a b c") is None
    assert dcc.parse_offer("bob", "SEND f notanaddress 5000 1") is None


def test_offers_are_written_as_they_are_read():
    text = dcc.send_text("my file.txt", "127.0.0.1", 5000, 12)
    assert text == 'SEND "my file.txt" 2130706433 5000 12'
    assert dcc.parse_offer("me", text) == Offer("send", "me", "my file.txt", "127.0.0.1", 5000, 12)
    assert dcc.chat_text("10.0.0.2", 6000) == "CHAT chat 167772162 6000"
    assert dcc.resume_text("f", 5000, 10) == "RESUME f 5000 10"
    assert dcc.accept_text("f", 0, 10, "t") == "ACCEPT f 0 10 t"


# -- transfers --------------------------------------------------------------------------------------


def _pair(tmp_path, data: bytes, *, offset: int = 0):
    source = tmp_path / "source.bin"
    source.write_bytes(data)
    target = tmp_path / "target.bin"
    if offset:
        target.write_bytes(data[:offset])
    sender = Transfer("send", "me", "source.bin", source, len(data), offset=offset, listener=dcc.listen())
    sender.port = sender.listener.getsockname()[1]
    receiver = Transfer("get", "bob", "source.bin", target, len(data), offset=offset)
    return sender, receiver, target


def test_a_file_goes_across_with_its_acknowledgements(tmp_path):
    data = os.urandom(300_000)
    sender, receiver, target = _pair(tmp_path, data)
    thread = threading.Thread(target=sender.send_listening)
    thread.start()
    receiver.receive_from("127.0.0.1", sender.port)
    thread.join(10)
    assert receiver.state == "done" and sender.state == "done", (receiver.error, sender.error)
    assert target.read_bytes() == data and receiver.done == sender.done == len(data)
    assert receiver.fraction == 1.0 and receiver.speed() > 0


def test_a_resumed_file_goes_on_from_where_it_stopped(tmp_path):
    data = os.urandom(100_000)
    sender, receiver, target = _pair(tmp_path, data, offset=40_000)
    thread = threading.Thread(target=sender.send_listening)
    thread.start()
    receiver.receive_from("127.0.0.1", sender.port)
    thread.join(10)
    assert receiver.state == "done" and target.read_bytes() == data


def test_a_passive_receiver_listens_and_the_sender_connects(tmp_path):
    data = os.urandom(50_000)
    source = tmp_path / "s.bin"
    source.write_bytes(data)
    receiver = Transfer("get", "bob", "s.bin", tmp_path / "r.bin", len(data), listener=dcc.listen())
    port = receiver.listener.getsockname()[1]
    sender = Transfer("send", "me", "s.bin", source, len(data))
    thread = threading.Thread(target=receiver.receive_listening)
    thread.start()
    sender.send_to("127.0.0.1", port)
    thread.join(10)
    assert receiver.state == "done" and (tmp_path / "r.bin").read_bytes() == data


def test_a_cancelled_wait_ends_cancelled(tmp_path):
    sender, _, _ = _pair(tmp_path, b"x" * 10)
    thread = threading.Thread(target=sender.send_listening)
    thread.start()
    sender.cancel()
    thread.join(5)
    assert sender.state == "cancelled" and sender.finished


def test_a_refused_connection_fails_with_why(tmp_path):
    listener = dcc.listen()
    port = listener.getsockname()[1]
    listener.close()
    receiver = Transfer("get", "bob", "f", tmp_path / "f", 10)
    receiver.receive_from("127.0.0.1", port)
    assert receiver.state == "failed" and receiver.error


def test_ports_are_taken_from_the_range_given():
    first = dcc.listen(ports=(0, 0))
    try:
        assert first.getsockname()[1] > 0
    finally:
        first.close()


# -- chat -------------------------------------------------------------------------------------------


def test_a_chat_carries_lines_both_ways():
    async def main():
        heard_a, heard_b, ended = [], [], []
        offering = Chat("bob", heard_a.append, ended.append)
        port = await offering.listen()
        accepting = Chat("me", heard_b.append, ended.append)
        await accepting.connect("127.0.0.1", port)
        accepting.send("hello from me")
        for _ in range(100):
            if heard_a:
                break
            await asyncio.sleep(0.01)
        offering.send("ünïcode back")
        for _ in range(100):
            if heard_b:
                break
            await asyncio.sleep(0.01)
        assert heard_a == ["hello from me"] and heard_b == ["ünïcode back"]
        await accepting.close()
        for _ in range(100):
            if ended:
                break
            await asyncio.sleep(0.01)
        assert ended and not accepting.connected
        await offering.close()
    asyncio.run(main())


def test_size_text_reads_well():
    from navigator_plugin_irc.transfers import size_text

    assert [size_text(n) for n in (812, 4300, 1_400_000, 3 * 1024 ** 3)] == ["812 B", "4.2 KB", "1.3 MB", "3.0 GB"]


@pytest.fixture(autouse=True)
def _no_leftover_threads():
    yield
    for thread in threading.enumerate():
        if thread is not threading.current_thread() and thread.name.startswith("Thread"):
            thread.join(0.5)

