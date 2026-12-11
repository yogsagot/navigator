"""One network's connection against a scripted server: logging in, keeping up, and what is said."""

from __future__ import annotations

import asyncio
import base64
import time

from fakeserver import FakeServer

from navigator_plugin_irc import commands as typed
from navigator_plugin_irc.networks import Network, Server
from navigator_plugin_irc.session import (BufferClosed, BufferOpened, BufferRenamed, DccOffer, Line, ListEntry,
                                          MembersChanged, Session, Timing, TopicChanged)

#: Short enough that reconnecting and pinging happen within a test.
QUICK = Timing(connect=2.0, quiet=5.0, burst=50, pace=0.01, retry_first=0.05, retry_most=0.2, goodbye=0.5)


def network(port: int, **values) -> Network:
    values.setdefault("nick", "me")
    return Network("Test", [Server("127.0.0.1", port, tls=False)], **values)


class Watch:
    """A session's events, kept; ``until`` waits for one that matches."""

    def __init__(self, session: Session) -> None:
        self.events: list = []
        session.listen(self.events.append)

    def lines(self, buffer: str | None = None, kind: str | None = None) -> list[Line]:
        return [event for event in self.events if isinstance(event, Line)
                and (buffer is None or event.buffer == buffer) and (kind is None or event.kind == kind)]

    async def until(self, test, timeout: float = 5.0):
        async def wait():
            while True:
                found = next((event for event in self.events if test(event)), None)
                if found is not None:
                    return found
                await asyncio.sleep(0.01)
        return await asyncio.wait_for(wait(), timeout)


async def settled(session: Session, test, timeout: float = 5.0) -> None:
    async def wait():
        while not test(session):
            await asyncio.sleep(0.01)
    await asyncio.wait_for(wait(), timeout)


async def logged_in(server: FakeServer, session: Session) -> None:
    """The server welcomes the client, and the session has read it: what it types now is sent."""
    await server.welcome()
    await settled(session, lambda s: s.registered)


def run(test):
    """*test* (an ``async def`` taking the server) against a fresh server."""
    async def main():
        async with FakeServer() as server:
            await test(server)
    asyncio.run(main())


# -- logging in -------------------------------------------------------------------------------------


def test_an_old_server_logs_in_with_nick_and_user_and_joins():
    async def test(server):
        session = Session(network(server.port, user="u", realname="Real Name", autojoin=["#a", "#keyed sesame"]),
                          timing=QUICK)
        session.start()
        await server.expect("CAP LS 302")
        assert await server.expect("NICK") == "NICK me"
        assert await server.expect("USER") == "USER u 0 * :Real Name"
        server.send(":irc.test CAP * LS :")
        await server.expect("CAP END")
        server.send(":irc.test 001 me :Welcome", ":irc.test 005 me NETWORK=Test CASEMAPPING=ascii :are supported")
        assert await server.expect("JOIN #a") == "JOIN #a"
        assert await server.expect("JOIN") == "JOIN #keyed sesame"
        assert session.registered and session.nick == "me" and session.support.network == "Test"
        assert session.support.casemapping == "ascii"
        await session.stop()
    run(test)


def test_a_server_password_goes_first():
    async def test(server):
        session = Session(network(server.port), passwords={"server": "hunter2"}, timing=QUICK)
        session.start()
        await server.expect("CAP LS")
        assert await server.expect("PASS") == "PASS hunter2"
        await session.stop()
    run(test)


def test_a_taken_nick_tries_the_alternates_then_adds_an_underscore():
    async def test(server):
        session = Session(network(server.port, alternates=["me2"]), timing=QUICK)
        session.start()
        await server.expect("USER")
        server.send(":irc.test 433 * me :Nickname is already in use")
        assert await server.expect("NICK") == "NICK me2"
        server.send(":irc.test 433 * me2 :Nickname is already in use")
        assert await server.expect("NICK") == "NICK me2_"
        server.send(":irc.test 001 me2_ :Welcome")
        await settled(session, lambda s: s.registered)
        assert session.nick == "me2_"
        await session.stop()
    run(test)


def test_sasl_plain_logs_in_before_cap_end():
    async def test(server):
        session = Session(network(server.port, sasl="plain", account="acct"), passwords={"sasl": "s3cret"},
                          timing=QUICK)
        watch = Watch(session)
        session.start()
        await server.expect("USER")
        server.send(":irc.test CAP * LS * :multi-prefix sasl=PLAIN,EXTERNAL", ":irc.test CAP * LS :server-time")
        assert await server.expect("CAP REQ") == "CAP REQ :sasl server-time multi-prefix"
        server.send(":irc.test CAP me ACK :sasl server-time multi-prefix")
        assert await server.expect("AUTHENTICATE") == "AUTHENTICATE PLAIN"
        server.send("AUTHENTICATE +")
        payload = (await server.expect("AUTHENTICATE")).split(" ", 1)[1]
        assert base64.b64decode(payload) == b"acct\0acct\0s3cret"
        server.send(":irc.test 900 me me!u@h acct :You are now logged in as acct",
                    ":irc.test 903 me :SASL authentication successful")
        await server.expect("CAP END")
        await watch.until(lambda e: isinstance(e, Line) and "logged in" in e.text)
        await session.stop()
    run(test)


def test_a_failed_sasl_login_says_so_and_goes_on():
    async def test(server):
        session = Session(network(server.port, sasl="plain"), passwords={"sasl": "wrong"}, timing=QUICK)
        watch = Watch(session)
        session.start()
        await server.expect("USER")
        server.send(":irc.test CAP * LS :sasl")
        await server.expect("CAP REQ")
        server.send(":irc.test CAP me ACK :sasl")
        await server.expect("AUTHENTICATE PLAIN")
        server.send("AUTHENTICATE +")
        await server.expect("AUTHENTICATE")
        server.send(":irc.test 904 me :SASL authentication failed")
        await server.expect("CAP END")
        found = await watch.until(lambda e: isinstance(e, Line) and e.kind == "error")
        assert "SASL" in found.text and "failed" in found.text
        await session.stop()
    run(test)


def test_sasl_is_not_asked_for_without_a_password():
    async def test(server):
        session = Session(network(server.port, sasl="plain"), timing=QUICK)
        session.start()
        await server.expect("USER")
        server.send(":irc.test CAP * LS :sasl multi-prefix")
        assert await server.expect("CAP REQ") == "CAP REQ multi-prefix"
        await session.stop()
    run(test)


def test_nickserv_is_told_the_password_once_welcomed():
    async def test(server):
        session = Session(network(server.port, nickserv=True, commands=["/mode me +x"]),
                          passwords={"nickserv": "pw"}, timing=QUICK)
        session.start()
        await logged_in(server, session)
        assert await server.expect("PRIVMSG NickServ") == "PRIVMSG NickServ :IDENTIFY me pw"
        assert await server.expect("MODE") == "MODE me +x"
        await session.stop()
    run(test)


# -- keeping up ------------------------------------------------------------------------------------


def test_ping_is_answered():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        session.start()
        await logged_in(server, session)
        server.send("PING :irc.test")
        assert await server.expect("PONG") == "PONG irc.test"
        await session.stop()
    run(test)


def test_a_quiet_server_is_pinged_and_its_answer_is_the_lag():
    async def test(server):
        session = Session(network(server.port), timing=Timing(quiet=0.2, retry_first=0.05, goodbye=0.2))
        session.start()
        await logged_in(server, session)
        token = (await server.expect("PING lag", 2.0)).split(" ", 1)[1]
        server.send(f":irc.test PONG irc.test :{token}")
        await settled(session, lambda s: s.lag is not None)
        assert 0 <= session.lag < 2
        await session.stop()
    run(test)


def test_a_server_quiet_after_a_ping_is_left_and_connected_again():
    async def test(server):
        session = Session(network(server.port), timing=Timing(quiet=0.15, retry_first=0.05, goodbye=0.2))
        watch = Watch(session)
        session.start()
        await logged_in(server, session)
        await server.expect("PING lag", 2.0)
        await watch.until(lambda e: isinstance(e, Line) and e.kind == "error" and "No answer" in e.text, 2.0)
        await server.connection(2)
        await session.stop()
    run(test)


def test_a_dropped_line_connects_again_and_joins_again():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        session.start()
        await logged_in(server, session)
        server.send(":me!u@h JOIN #kept")
        await settled(session, lambda s: s.channel("#kept") is not None and s.channel("#kept").joined)
        await server.drop()
        await server.connection(2)
        await logged_in(server, session)
        assert await server.expect("JOIN") == "JOIN #kept"
        await session.stop()
    run(test)


def test_stop_says_goodbye_and_does_not_come_back():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        session.start()
        await logged_in(server, session)
        stopping = asyncio.get_running_loop().create_task(session.stop("see you"))
        assert await server.expect("QUIT") == "QUIT :see you"
        await server.drop()
        await stopping
        await asyncio.sleep(0.3)
        assert server.clients == 1 and not session.running and not session.connected
    run(test)


def test_quit_typed_does_not_come_back_either():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        session.start()
        await logged_in(server, session)
        session.do(typed.Quit("bye"))
        assert await server.expect("QUIT") == "QUIT bye"
        await server.drop()
        await asyncio.sleep(0.3)
        assert server.clients == 1
    run(test)


def test_what_is_sent_is_paced_after_a_burst():
    async def test(server):
        session = Session(network(server.port), timing=Timing(burst=2, pace=0.2, goodbye=0.2))
        session.start()
        await logged_in(server, session)
        for number in range(4):
            session.do(typed.Raw(f"PRIVMSG #a :{number}"))
        arrived = []
        for number in range(4):
            await server.expect(f"PRIVMSG #a :{number}")
            arrived.append(time.monotonic())
        assert arrived[1] - arrived[0] < 0.1  # the burst
        assert arrived[3] - arrived[2] >= 0.15  # then paced
        await session.stop()
    run(test)


# -- channels -------------------------------------------------------------------------------------


def test_a_channel_s_members_topic_and_modes_are_followed():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        watch = Watch(session)
        session.start()
        await logged_in(server, session)
        session.do(typed.Join(("#chan",)))
        await server.expect("JOIN #chan")
        server.send(":me!u@h JOIN #chan",
                    ":irc.test 332 me #chan :The topic",
                    ":irc.test 333 me #chan setter!x@y 1700000000",
                    ":irc.test 353 me = #chan :@op +voiced me",
                    ":irc.test 353 me = #chan :plain",
                    ":irc.test 366 me #chan :End of /NAMES list.")
        opened = await watch.until(lambda e: isinstance(e, BufferOpened))
        assert opened == BufferOpened("#chan", "channel", True)
        await settled(session, lambda s: len(s.channel("#chan").members) == 4)
        channel = session.channel("#CHAN")
        assert channel.topic == "The topic" and channel.topic_by == "setter"
        assert {member.nick: member.marks for member in channel.members.values()} == {
            "op": "@", "voiced": "+", "me": "", "plain": ""}
        server.send(":op!o@h MODE #chan +ov plain plain", ":other!o@h JOIN #chan",
                    ":voiced!v@h NICK loud", ":plain!p@h PART #chan :bye", ":other!o@h QUIT :gone",
                    ":op!o@h TOPIC #chan :New topic")
        await watch.until(lambda e: isinstance(e, TopicChanged) and channel.topic == "New topic")
        assert {member.nick: member.marks for member in channel.members.values()} == {
            "op": "@", "loud": "+", "me": ""}
        kinds = [line.kind for line in watch.lines("#chan")]
        assert kinds == ["join", "topic", "mode", "join", "nick", "part", "quit", "topic"]
        assert any(isinstance(e, MembersChanged) for e in watch.events)
        await session.stop()
    run(test)


def test_being_kicked_leaves_the_tab_open_and_not_joined():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        watch = Watch(session)
        session.start()
        await logged_in(server, session)
        server.send(":me!u@h JOIN #c", ":op!o@h KICK #c me :out")
        found = await watch.until(lambda e: isinstance(e, Line) and e.kind == "kick")
        assert found.highlight and "out" in found.text
        assert session.channel("#c") is not None and not session.channel("#c").joined
        await session.stop()
    run(test)


def test_closing_a_channel_tab_parts_it():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        watch = Watch(session)
        session.start()
        await logged_in(server, session)
        server.send(":me!u@h JOIN #c")
        await settled(session, lambda s: s.channel("#c") is not None)
        session.do(typed.Close("done here"), "#c")
        assert await server.expect("PART") == "PART #c :done here"
        assert await watch.until(lambda e: isinstance(e, BufferClosed)) == BufferClosed("#c")
        assert session.channel("#c") is None
        await session.stop()
    run(test)


# -- messages -------------------------------------------------------------------------------------


def test_messages_go_to_their_buffers_and_the_nick_highlights():
    async def test(server):
        session = Session(network(server.port), highlights=("navigator",), timing=QUICK)
        watch = Watch(session)
        session.start()
        await logged_in(server, session)
        server.send(":me!u@h JOIN #c",
                    "@time=2026-12-11T09:30:00.000Z :bob!b@h PRIVMSG #c :hello all",
                    ":bob!b@h PRIVMSG #c :hey ME, look",
                    ":bob!b@h PRIVMSG #c :someone said Navigator?",
                    ":bob!b@h PRIVMSG #c :a menu for meals",  # "me" inside words is no highlight
                    ":bob!b@h PRIVMSG #c :\x01ACTION waves\x01",
                    ":bob!b@h PRIVMSG me :psst")
        await watch.until(lambda e: isinstance(e, Line) and e.text == "psst")
        lines = watch.lines("#c", "message")
        assert [line.highlight for line in lines] == [False, True, True, False]
        assert lines[0].time.hour == 9 and lines[0].time.minute == 30 and lines[0].nick == "bob"
        assert watch.lines("#c", "action")[0].text == "waves"
        assert BufferOpened("bob", "query") in watch.events
        assert watch.lines("bob")[0].highlight
        await session.stop()
    run(test)


def test_ctcp_queries_are_answered_and_dcc_is_handed_on():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        watch = Watch(session)
        session.start()
        await logged_in(server, session)
        server.send(":bob!b@h PRIVMSG me :\x01VERSION\x01", ":bob!b@h PRIVMSG me :\x01PING 123\x01",
                    ":bob!b@h PRIVMSG me :\x01DCC SEND file.txt 2130706433 5000 12\x01")
        assert (await server.expect("NOTICE bob")).startswith("NOTICE bob :\x01VERSION Navigator")
        assert await server.expect("NOTICE bob") == "NOTICE bob :\x01PING 123\x01"
        offer = await watch.until(lambda e: isinstance(e, DccOffer))
        assert offer == DccOffer("bob", "SEND file.txt 2130706433 5000 12")
        assert not any(isinstance(e, BufferOpened) for e in watch.events)
        await session.stop()
    run(test)


def test_notices_from_the_server_go_to_the_status():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        watch = Watch(session)
        session.start()
        await logged_in(server, session)
        server.send(":irc.test NOTICE me :*** Server notice", ":NickServ!s@services NOTICE me :You are identified")
        await watch.until(lambda e: isinstance(e, Line) and "identified" in e.text)
        assert [line.buffer for line in watch.lines(kind="notice")] == ["", ""]
        await session.stop()
    run(test)


def test_a_query_follows_its_nick():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        watch = Watch(session)
        session.start()
        await logged_in(server, session)
        server.send(":bob!b@h PRIVMSG me :hi", ":bob!b@h NICK robert")
        renamed = await watch.until(lambda e: isinstance(e, BufferRenamed))
        assert renamed == BufferRenamed("bob", "robert") and session.buffer_of("ROBERT") == "robert"
        await session.stop()
    run(test)


def test_my_own_nick_change_is_followed():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        session.start()
        await logged_in(server, session)
        session.do(typed.Nick("newme"))
        await server.expect("NICK newme")
        server.send(":me!u@h NICK :newme")
        await settled(session, lambda s: s.nick == "newme")
        await session.stop()
    run(test)


def test_list_entries_are_events():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        watch = Watch(session)
        session.start()
        await logged_in(server, session)
        session.do(typed.List())
        await server.expect("LIST")
        server.send(":irc.test 321 me Channel :Users Name", ":irc.test 322 me #py 42 :\x02Python\x02 talk",
                    ":irc.test 323 me :End of /LIST")
        await watch.until(lambda e: isinstance(e, ListEntry) and e.done)
        assert ListEntry("#py", 42, "Python talk") in watch.events
        await session.stop()
    run(test)


# -- what is typed --------------------------------------------------------------------------------


def test_said_text_is_sent_split_and_shown_as_mine():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        watch = Watch(session)
        session.start()
        await logged_in(server, session)
        server.send(":me!u@h JOIN #c")
        await settled(session, lambda s: s.channel("#c") is not None)
        long = " ".join(["word"] * 200)
        session.do(typed.Say("#c", long), "#c")
        pieces = []
        while " ".join(pieces) != long:
            line = await server.expect("PRIVMSG #c")
            assert len(line.encode()) <= 510
            pieces.append(line[len("PRIVMSG #c :"):])
        assert len(pieces) == 3
        session.do(typed.Say("#c", "waves", action=True), "#c")
        assert await server.expect("PRIVMSG #c :\x01ACTION") == "PRIVMSG #c :\x01ACTION waves\x01"
        mine = watch.lines("#c")
        assert [line.own for line in mine[-2:]] == [True, True] and mine[-1].kind == "action"
        session.do(typed.Ban("#c", "bob!*@*", kick=True, reason="bye"), "#c")
        assert await server.expect("MODE") == "MODE #c +b bob!*@*"
        assert await server.expect("KICK") == "KICK #c bob bye"
        session.do(typed.Raw("PRIVMSG #c :a\r\nQUIT"), "#c")
        assert watch.lines("#c", "error")
        await session.stop()
    run(test)


def test_a_message_to_a_nick_opens_its_query():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        watch = Watch(session)
        session.start()
        await logged_in(server, session)
        session.do(typed.Query("bob", "hello"), "")
        assert await server.expect("PRIVMSG bob") == "PRIVMSG bob hello"
        assert BufferOpened("bob", "query", True) in watch.events
        assert watch.lines("bob")[0].own
        await session.stop()
    run(test)


def test_typing_while_not_connected_says_so():
    async def test(server):
        session = Session(network(server.port), timing=QUICK)
        watch = Watch(session)
        session.do(typed.Say("#c", "hi"), "#c")
        assert watch.lines("#c", "error")[0].text == "Not connected"
        session.do(typed.Nick("early"), "")
        assert session.nick == "early"
    run(test)


def test_no_server_is_said():
    async def test(server):
        session = Session(Network("Empty", nick="me"), timing=QUICK)
        watch = Watch(session)
        session.start()
        await watch.until(lambda e: isinstance(e, Line) and e.kind == "error")
        await session.stop()
    run(test)


def test_a_refused_connection_is_tried_again():
    async def test(server):
        port = server.port
        await server.__aexit__()
        session = Session(network(port), timing=QUICK)
        watch = Watch(session)
        session.start()
        await watch.until(lambda e: isinstance(e, Line) and "again" in e.text)
        await session.stop()
        assert not session.running
    asyncio.run(_with_server(test))


async def _with_server(test):
    server = FakeServer()
    await server.__aenter__()
    await test(server)


# -- TLS --------------------------------------------------------------------------------------------


def _self_signed(folder):
    """A certificate for 127.0.0.1 signed by itself, made with openssl: what a TLS test server serves."""
    import shutil
    import ssl
    import subprocess

    if shutil.which("openssl") is None:
        import pytest

        pytest.skip("openssl is not installed")
    cert, key = folder / "cert.pem", folder / "key.pem"
    subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", str(key), "-out",
                    str(cert), "-days", "1", "-subj", "/CN=127.0.0.1", "-addext", "subjectAltName=IP:127.0.0.1"],
                   check=True, capture_output=True)
    context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    context.load_cert_chain(cert, key)
    return context


def test_tls_connects_when_the_certificate_is_not_checked(tmp_path):
    context = _self_signed(tmp_path)

    async def main():
        async with FakeServer(context) as server:
            session = Session(Network("Test", [Server("127.0.0.1", server.port, tls=True, verify=False)], nick="me"),
                              timing=QUICK)
            session.start()
            await logged_in(server, session)
            assert session.registered
            await session.stop()
    asyncio.run(main())


def test_tls_refuses_a_certificate_it_can_not_check(tmp_path):
    context = _self_signed(tmp_path)

    async def main():
        async with FakeServer(context) as server:
            session = Session(Network("Test", [Server("127.0.0.1", server.port, tls=True)], nick="me"),
                              timing=QUICK)
            watch = Watch(session)
            session.start()
            found = await watch.until(lambda e: isinstance(e, Line) and e.kind == "error")
            assert "certificate" in found.text.lower() and not session.registered
            await session.stop()
    asyncio.run(main())
