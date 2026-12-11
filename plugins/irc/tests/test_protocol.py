"""The IRC line read and written as servers and clients send it."""

from __future__ import annotations

import pytest

from navigator_plugin_irc.protocol import (ISupport, Message, Prefix, casefold, compose, ctcp, ctcp_message,
                                           parse, split_text)


def test_a_privmsg_with_a_full_source():
    message = parse(":nick!~user@host.example PRIVMSG #chan :hello there\r\n")
    assert message == Message("PRIVMSG", ("#chan", "hello there"), Prefix("nick", "~user", "host.example"))
    assert message.nick == "nick" and message.text == "hello there" and message.param(0) == "#chan"
    assert message.param(5, "none") == "none"


def test_a_numeric_from_a_server():
    message = parse(":irc.example.net 001 me :Welcome to the network, me")
    assert message.command == "001" and message.source == Prefix("irc.example.net")
    assert message.nick == "irc.example.net" and message.params == ("me", "Welcome to the network, me")


def test_a_line_with_no_source_and_no_trailing():
    assert parse("PING irc.example.net") == Message("PING", ("irc.example.net",))
    assert parse("PING :irc.example.net") == Message("PING", ("irc.example.net",))
    assert parse("join #a") == Message("JOIN", ("#a",))  # a command is upper-cased


def test_an_empty_trailing_is_a_parameter():
    assert parse(":n!u@h TOPIC #chan :").params == ("#chan", "")


def test_a_trailing_keeps_its_colons_and_spaces():
    message = parse(":n!u@h PRIVMSG #c :: a  b :c ")
    assert message.text == ": a  b :c "


def test_ircv3_tags_are_read_and_unescaped():
    line = "@time=2026-12-11T10:00:00.000Z;msgid=abc;+draft/reply=x\\sy\\:z\\\\w;flag :n!u@h PRIVMSG #c :hi"
    message = parse(line)
    assert message.tags == {"time": "2026-12-11T10:00:00.000Z", "msgid": "abc", "+draft/reply": "x y;z\\w",
                            "flag": ""}
    assert message.command == "PRIVMSG" and message.text == "hi"


def test_a_line_with_no_command_is_refused():
    with pytest.raises(ValueError):
        parse(":source.only")
    with pytest.raises(ValueError):
        parse("")


def test_a_source_of_nick_and_host_alone():
    assert Prefix.parse("nick@host") == Prefix("nick", "", "host")
    assert str(Prefix("n", "u", "h")) == "n!u@h" and str(Prefix("server.net")) == "server.net"


def test_compose_makes_the_last_parameter_trailing_when_it_must():
    assert compose("privmsg", "#chan", "hello there") == "PRIVMSG #chan :hello there"
    assert compose("NICK", "me") == "NICK me"
    assert compose("TOPIC", "#chan", "") == "TOPIC #chan :"
    assert compose("PRIVMSG", "#c", ":)") == "PRIVMSG #c ::)"
    assert compose("PRIVMSG", "#c", "x", tags={"+typing": "active", "label": "a b"}) == \
        "@+typing=active;label=a\\sb PRIVMSG #c x"


def test_compose_refuses_what_would_break_the_line():
    with pytest.raises(ValueError):
        compose("PRIVMSG", "#c", "one\r\nQUIT")
    with pytest.raises(ValueError):
        compose("PRIVMSG", "#a #b", "x")


def test_composed_lines_parse_back():
    for params in (("#c", "hi"), ("#c", ""), ("#c", ":x y"), ("me",)):
        assert parse(compose("PRIVMSG", *params)).params == params


def test_ctcp_both_ways():
    assert ctcp("\x01ACTION waves at you\x01") == ("ACTION", "waves at you")
    assert ctcp("\x01version\x01") == ("VERSION", "")
    assert ctcp("\x01PING 12345") == ("PING", "12345")  # no closing delimiter, as some clients send
    assert ctcp("plain text") is None and ctcp("\x01\x01") is None
    assert ctcp_message("action", "waves") == "\x01ACTION waves\x01"
    assert ctcp_message("VERSION") == "\x01VERSION\x01"


def test_casemapping_folds_as_the_server_says():
    assert casefold("Nick[Away]") == "nick{away}"
    assert casefold("a~b\\c") == "a^b|c"
    assert casefold("a~b", "strict-rfc1459") == "a~b"
    assert casefold("Ünï[x]", "ascii") == "Ünï[x]"  # ascii folds A-Z only, and no brackets
    assert casefold("ABC[", "ascii") == "abc["


def test_isupport_reads_its_tokens():
    support = ISupport()
    support.update(("me", "NETWORK=Libera.Chat", "CASEMAPPING=ascii", "CHANTYPES=#", "PREFIX=(qaohv)~&@%+",
                    "CHANMODES=IXZbew,k,fjl,ACDKMNOPQRSTcgimnprstuz", "NICKLEN=16", "EXCEPTS",
                    "are supported by this server"))
    assert support.network == "Libera.Chat" and support.casemapping == "ascii" and support.chantypes == "#"
    assert support.prefix_modes == "qaohv" and support.prefix_marks == "~&@%+"
    assert support.chanmodes[1] == "k" and support.nicklen == 16 and "EXCEPTS" in support.tokens
    assert support.is_channel("#x") and not support.is_channel("&x")
    assert support.split_prefixes("~@nick") == ("~@", "nick")
    assert support.mode_mark("h") == "%" and support.mode_mark("x") == ""
    assert support.rank("@+") == 2 and support.rank("") == 5
    assert support.takes_parameter("o", True) and support.takes_parameter("k", False)
    assert support.takes_parameter("l", True) and not support.takes_parameter("l", False)
    assert not support.takes_parameter("m", True)
    support.update(("me", "-EXCEPTS", "are supported"))
    assert "EXCEPTS" not in support.tokens
    assert support.same("Nick", "nick")


def test_long_text_is_cut_at_spaces_within_the_byte_limit():
    text = "word " * 40
    pieces = split_text(text.strip(), 50)
    assert all(len(piece.encode()) <= 50 for piece in pieces)
    assert " ".join(pieces) == text.strip()


def test_long_text_never_cuts_inside_a_character():
    text = "ā" * 100  # two bytes each, no spaces
    pieces = split_text(text, 21)
    assert all(len(piece.encode()) <= 21 for piece in pieces) and "".join(pieces) == text


def test_short_text_is_one_piece():
    assert split_text("hi", 400) == ["hi"] and split_text("", 400) == [""]
