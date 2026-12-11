"""A tab's state alone: activity, history, Tab completion, and its lines laid out."""

from __future__ import annotations

from datetime import UTC, datetime

from navigator_plugin_irc.buffers import EVENTS, HIGHLIGHT, MESSAGES, NONE, Buffer, complete, recall
from navigator_plugin_irc.formatting import BOLD
from navigator_plugin_irc.log_view import layout, nick_role
from navigator_plugin_irc.nick_list import ordered
from navigator_plugin_irc.protocol import ISupport
from navigator_plugin_irc.session import Line, Member

NOON = datetime(2026, 12, 11, 12, 0, tzinfo=UTC)


def line(kind="message", text="hi", nick="bob", **extra) -> Line:
    return Line("#c", kind, text, nick=nick, time=NOON, **extra)


def test_activity_rises_with_what_happens_in_a_tab_not_shown():
    buffer = Buffer("#c", "channel")
    buffer.add(line("join", "bob has joined"), 100, shown=False)
    assert buffer.activity == EVENTS
    buffer.add(line(), 100, shown=False)
    assert buffer.activity == MESSAGES
    buffer.add(line(highlight=True), 100, shown=False)
    buffer.add(line(), 100, shown=False)
    assert buffer.activity == HIGHLIGHT
    shown = Buffer("#d", "channel")
    shown.add(line(highlight=True), 100, shown=True)
    assert shown.activity == NONE


def test_lines_are_capped_and_speakers_remembered_latest_first():
    buffer = Buffer("#c", "channel")
    for number in range(5):
        buffer.add(line(text=str(number), nick=f"n{number % 2}"), 3, shown=True)
    assert [each.text for each in buffer.lines] == ["2", "3", "4"]
    assert buffer.speakers == ["n0", "n1"]
    buffer.add(line(nick="me", own=True), 3, shown=True)
    assert buffer.speakers == ["n0", "n1"]


def test_history_is_recalled_with_the_draft_kept():
    buffer = Buffer("#c", "channel")
    for text in ("one", "two", "two", "three"):
        buffer.remember(text)
    assert buffer.history == ["one", "two", "three"]
    assert recall(buffer, -1, "typing") == "three"
    assert recall(buffer, -1, "three") == "two"
    assert recall(buffer, -1, "two") == "one"
    assert recall(buffer, -1, "one") is None
    assert recall(buffer, 1, "one") == "two"
    assert recall(buffer, 1, "two") == "three"
    assert recall(buffer, 1, "three") == "typing"
    assert recall(buffer, 1, "typing") is None


def fold(text: str) -> str:
    return text.lower()


def test_a_nick_completes_at_the_start_with_a_colon_and_tab_cycles():
    text, cursor, state = complete("al", 2, nicks=["alice", "Albert", "bob"], channels=[], fold=fold)
    assert (text, cursor) == ("alice: ", 7)
    text, cursor, state = complete(text, cursor, nicks=[], channels=[], fold=fold, state=state)
    assert (text, cursor) == ("Albert: ", 8)
    text, cursor, state = complete(text, cursor, nicks=[], channels=[], fold=fold, state=state)
    assert text == "alice: "


def test_a_nick_mid_line_a_channel_and_a_command():
    assert complete("ask bo now", 6, nicks=["bob"], channels=[], fold=fold)[:2] == ("ask bob  now", 8)
    assert complete("see #nav", 8, nicks=[], channels=["#navigator"], fold=fold)[:2] == ("see #navigator ", 15)
    assert complete("/jo", 3, nicks=[], channels=[], fold=fold)[:2] == ("/join ", 6)
    assert complete("zz", 2, nicks=["bob"], channels=[], fold=fold) == ("zz", 2, None)
    assert complete("", 0, nicks=["bob"], channels=[], fold=fold) == ("", 0, None)


def test_members_are_ordered_by_rank_then_name():
    support = ISupport()
    members = [Member("zed"), Member("amy", "+"), Member("Bob", "@"), Member("al")]
    assert [member.nick for member in ordered(members, support)] == ["Bob", "amy", "al", "zed"]


def test_lines_are_laid_out_with_time_nick_and_wrapping():
    rows = layout([line(text="one two three four five six seven eight nine ten", nick="bob")], 30)
    texts = ["".join(piece.text for piece in row.pieces) for row in rows]
    assert texts[0].startswith("12:00 <bob> one two") or texts[0].startswith(
        NOON.astimezone().strftime("%H:%M") + " <bob> one two")
    assert all(len(text) <= 30 for text in texts) and len(texts) > 1
    assert texts[1].startswith(" " * 10)
    assert [row.first for row in rows] == [True] + [False] * (len(rows) - 1)


def test_a_layout_keeps_formatting_and_marks_links():
    rows = layout([line(text=f"{BOLD}bold{BOLD} https://x.org/a")], 80, timestamp="")
    pieces = rows[0].pieces
    assert pieces[0].text == "<bob> " and pieces[0].role == nick_role("bob")
    bold = next(piece for piece in pieces if piece.text == "bold")
    assert bold.span is not None and bold.span.bold
    assert any(piece.span is not None and piece.span.link == "https://x.org/a" for piece in pieces)


def test_colours_off_shows_plain_text():
    rows = layout([line(text=f"{BOLD}bold{BOLD}")], 80, timestamp="", colours=False)
    assert all(piece.span is None for piece in rows[0].pieces)
    assert "".join(piece.text for piece in rows[0].pieces) == "<bob> bold"


def test_events_actions_and_errors_have_their_marks():
    rows = layout([line("join", "dave has joined"), line("action", "waves"), line("error", "oops", nick="")], 80,
                  timestamp="")
    texts = ["".join(piece.text for piece in row.pieces) for row in rows]
    assert texts == ["* dave has joined", "* bob waves", "!! oops"]


def test_a_nick_keeps_its_colour():
    assert nick_role("Bob") == nick_role("bob")
    assert {nick_role(f"user{number}") for number in range(40)} > {nick_role("x")}
