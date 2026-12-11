"""What is typed into a buffer, as an action."""

from __future__ import annotations

import pytest

from navigator_plugin_irc.commands import (Away, Ban, Clear, Close, Ctcp, Dcc, Invite, Join, Kick, List, Mode, Names,
                                           Nick, Notice, Part, Problem, Query, Quit, Raw, Say, Topic, Whois,
                                           parse_input)


def test_words_are_said_to_the_buffer():
    assert parse_input("hello", "#chan") == Say("#chan", "hello")
    assert parse_input("hi", "friend") == Say("friend", "hi")
    assert parse_input("   ", "#chan") is None


def test_the_status_buffer_has_no_one_to_say_to():
    assert isinstance(parse_input("hello", ""), Problem)
    assert isinstance(parse_input("/me waves", ""), Problem)


def test_a_double_slash_says_the_slash():
    assert parse_input("//etc/passwd is a file", "#c") == Say("#c", "/etc/passwd is a file")
    assert parse_input("/ shrug", "#c") == Say("#c", "shrug")


def test_me_msg_notice_ctcp_query():
    assert parse_input("/me waves", "#c") == Say("#c", "waves", action=True)
    assert parse_input("/msg bob hi there", "#c") == Say("bob", "hi there")
    assert parse_input("/notice bob psst", "") == Notice("bob", "psst")
    assert parse_input("/ctcp bob version", "") == Ctcp("bob", "VERSION")
    assert parse_input("/query bob", "") == Query("bob")
    assert parse_input("/q bob hey", "") == Query("bob", "hey")


def test_join_adds_the_hash_and_takes_keys():
    assert parse_input("/join #a,b secret", "") == Join(("#a", "#b"), ("secret",))
    assert parse_input("/j &local", "") == Join(("&local",))


def test_part_topic_and_kick_default_to_the_channel_typed_in():
    assert parse_input("/part", "#c") == Part("#c")
    assert parse_input("/part #other bye all", "#c") == Part("#other", "bye all")
    assert parse_input("/topic", "#c") == Topic("#c")
    assert parse_input("/topic new topic here", "#c") == Topic("#c", "new topic here")
    assert parse_input("/kick bob be nice", "#c") == Kick("#c", "bob", "be nice")
    assert isinstance(parse_input("/part", "bob"), Problem)


def test_ban_makes_a_mask_and_kb_kicks_too():
    assert parse_input("/ban bob", "#c") == Ban("#c", "bob!*@*")
    assert parse_input("/ban *!*@bad.host", "#c") == Ban("#c", "*!*@bad.host")
    assert parse_input("/kb bob flooding", "#c") == Ban("#c", "bob!*@*", kick=True, reason="flooding")


def test_op_and_voice_are_modes():
    assert parse_input("/op a b", "#c") == Mode("#c", ("+oo", "a", "b"))
    assert parse_input("/devoice a", "#c") == Mode("#c", ("-v", "a"))
    assert isinstance(parse_input("/op a", "bob"), Problem)


def test_mode_names_its_target_or_takes_the_buffer():
    assert parse_input("/mode +m", "#c") == Mode("#c", ("+m",))
    assert parse_input("/mode #x +k key", "#c") == Mode("#x", ("+k", "key"))
    assert parse_input("/mode me +i", "") == Mode("me", ("+i",))


def test_the_rest():
    assert parse_input("/nick newme", "") == Nick("newme")
    assert parse_input("/invite bob", "#c") == Invite("bob", "#c")
    assert parse_input("/whois", "bob") == Whois("bob")
    assert parse_input("/names", "#c") == Names("#c")
    assert parse_input("/away lunch", "") == Away("lunch")
    assert parse_input("/back", "") == Away("")
    assert parse_input("/quit so long", "") == Quit("so long")
    assert parse_input("/list *python*", "") == List("*python*")
    assert parse_input("/raw PRIVMSG #c :x", "") == Raw("PRIVMSG #c :x")
    assert parse_input("/dcc send bob /tmp/file name.txt", "") == Dcc("send", "bob", "/tmp/file name.txt")
    assert parse_input("/dcc chat bob", "") == Dcc("chat", "bob")
    assert parse_input("/clear", "#c") == Clear()
    assert parse_input("/close", "#c") == Close()


def test_an_unknown_command_goes_raw():
    assert parse_input("/knock #c please", "") == Raw("KNOCK #c please")


@pytest.mark.parametrize("line", ["/msg bob", "/nick", "/nick two words", "/kick", "/join", "/dcc get bob",
                                  "/raw", "/me"])
def test_a_misuse_says_how(line):
    found = parse_input(line, "#c")
    assert isinstance(found, Problem) and found.text
