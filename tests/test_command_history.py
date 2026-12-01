"""Alt+F8: DOS Navigator's *Commands history* (``CmdHistory``, ``TTHistList``)."""

from __future__ import annotations

import pytest

from conftest import FakeTerminal, Until, run_app, key_bar_hints
from navkit.events import KeyEvent

from navigator.__main__ import Navigator
from navml.history import HISTORY


@pytest.fixture
def app(tmp_path, monkeypatch):
    monkeypatch.setattr("navigator.lib.system.subshell.Subshell.start", lambda self, *a, **k: None)
    for command in ("ls", "pwd", "make"):
        HISTORY.add("command", command)
    return Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24))


def listing(a) -> bool:
    return a.modal is not None and a.modal.title == "Commands history"


def test_the_oldest_at_the_top_the_cursor_on_the_newest_and_drop_puts_it_on_the_line(app):
    seen = {}
    run_app(app, [KeyEvent("f8", alt=True), Until(listing),
                  lambda a: seen.update(items=list(a.modal.commands.items), at=a.modal.commands.selected),
                  KeyEvent("up"), KeyEvent("d", alt=True), lambda a: None,
                  lambda a: seen.update(line=a.shell.command_line.value, modal=a.modal)])
    assert seen["items"] == ["ls", "pwd", "make"] and seen["at"] == "make"
    assert seen["line"] == "pwd" and seen["modal"] is None


def test_run_runs_it(app):
    ran = []
    app.shell.run_command = lambda command, typed=True: ran.append(command)
    run_app(app, [KeyEvent("f8", alt=True), Until(listing), KeyEvent("enter"), lambda a: None])
    assert ran == ["make"]


def test_a_marked_command_is_kept_from_kill_and_del_kills_the_rest(app):
    seen = {}
    run_app(app, [KeyEvent("f8", alt=True), Until(listing),
                  KeyEvent("home"), KeyEvent("space"), KeyEvent("delete"),
                  KeyEvent("down"), KeyEvent("k", alt=True), lambda a: None,
                  lambda a: seen.update(items=list(a.modal.commands.items), kept=set(a.modal.commands.kept)),
                  KeyEvent("escape"), lambda a: None])
    assert seen["items"] == ["ls", "make"] and seen["kept"] == {"ls"}
    assert HISTORY.entries("command") == ["make", "ls"] and HISTORY.is_pinned("command", "ls")


def test_edit_changes_a_command_and_keeps_its_mark(app):
    seen = {}

    def retype(a):
        a.modal.line.value = "make all"

    run_app(app, [KeyEvent("f8", alt=True), Until(listing), KeyEvent("space"),
                  KeyEvent("e", alt=True), Until(lambda a: a.modal is not None and a.modal.title == "Edit History"),
                  lambda a: seen.update(was=a.modal.line.value), retype, KeyEvent("enter"), Until(listing),
                  lambda a: seen.update(items=list(a.modal.commands.items), at=a.modal.commands.selected),
                  KeyEvent("escape"), lambda a: None])
    assert seen["was"] == "make"
    assert seen["items"] == ["ls", "pwd", "make all"] and seen["at"] == "make all"
    assert HISTORY.is_pinned("command", "make all")


def bottom_row(a) -> str:
    modal = a.modal
    ox, oy = modal.offset()
    y = oy + modal.y + modal.height - 1
    return "".join(a._front.get(x, y)[0] or " " for x in range(ox + modal.x, ox + modal.x + modal.width))


def test_the_key_bar_names_the_list_s_own_keys_and_the_frame_does_not(app):
    seen = {}
    run_app(app, [KeyEvent("f8", alt=True), Until(listing), lambda a: None,
                  lambda a: seen.update(hints=key_bar_hints(a), row=bottom_row(a)), KeyEvent("escape"),
                  lambda a: None, lambda a: seen.update(after=key_bar_hints(a))])
    assert seen["hints"] == [("Space", "Keep"), ("←→", "Next kept")]
    assert "Space" not in seen["row"]
    assert seen["after"] == []


def test_typing_on_the_list_filters_it_and_esc_empties_the_filter_then_cancels(app):
    seen = {}
    run_app(app, [KeyEvent("f8", alt=True), Until(listing),
                  lambda a: seen.update(focus=a.modal.commands.focused),
                  KeyEvent("P", char="P"), lambda a: None,
                  lambda a: seen.update(items=list(a.modal.commands.items), line=a.modal.filter.value,
                                        on_line=a.modal.filter.focused),
                  KeyEvent("down"), KeyEvent("escape"), lambda a: None,
                  lambda a: seen.update(after=list(a.modal.commands.items), at=a.modal.commands.selected),
                  KeyEvent("escape"), lambda a: None, lambda a: seen.update(modal=a.modal)])
    assert seen["focus"]
    assert seen["items"] == ["pwd"] and seen["line"] == "P" and seen["on_line"]
    assert seen["after"] == ["ls", "pwd", "make"] and seen["at"] == "pwd"
    assert seen["modal"] is None


def test_a_mark_made_under_a_filter_is_kept_and_kill_keeps_the_filter(app):
    seen = {}
    run_app(app, [KeyEvent("f8", alt=True), Until(listing),
                  KeyEvent("m", char="m"), KeyEvent("down"), KeyEvent("space"),
                  KeyEvent("a", char="a"), lambda a: None,
                  lambda a: seen.update(items=list(a.modal.commands.items)),
                  KeyEvent("backspace"), KeyEvent("backspace"), lambda a: None,
                  lambda a: seen.update(all=list(a.modal.commands.items), kept=set(a.modal.commands.kept)),
                  KeyEvent("escape"), lambda a: None])
    assert seen["items"] == ["make"]
    assert seen["all"] == ["ls", "pwd", "make"] and seen["kept"] == {"make"}
    assert HISTORY.is_pinned("command", "make")
