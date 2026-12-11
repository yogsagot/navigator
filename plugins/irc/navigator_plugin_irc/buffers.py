"""What the IRC window keeps for each tab, and what typing in it needs: history and Tab completion.

Plain Python, no widget: the window holds a list of :class:`Buffer` and shows
one; the tests read these alone.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from navigator_plugin_irc.commands import COMMANDS
from navigator_plugin_irc.session import Line

__all__ = ["ACTIVITY", "Buffer", "Completion", "complete", "recall"]

#: How much happened in a tab not looked at: nothing, events (joins...), messages, a highlight.
ACTIVITY = (NONE, EVENTS, MESSAGES, HIGHLIGHT) = (0, 1, 2, 3)


@dataclass
class Buffer:
    """One tab: the network's status (*name* ``""``), a channel, or a query."""

    name: str
    kind: str
    lines: tuple[Line, ...] = ()
    activity: int = NONE
    #: What was typed here, newest last, and where Up/Down are in it (``len(history)``: the draft).
    history: list[str] = field(default_factory=list)
    recalled: int = 0
    draft: str = ""
    #: Nicks most recently heard here, latest first: Tab offers them first.
    speakers: list[str] = field(default_factory=list)
    #: Whether its log was at the bottom, and where, when another tab was shown.
    following: bool = True
    scroll: int = 0

    def add(self, line: Line, limit: int, *, shown: bool) -> None:
        """*line* kept (the oldest dropped past *limit*); its activity counted when the tab is not *shown*."""
        lines = self.lines + (line,)
        self.lines = lines[-limit:] if limit > 0 else lines
        if line.nick and line.kind in ("message", "action") and not line.own:
            self.speakers = [line.nick] + [nick for nick in self.speakers if nick != line.nick][:49]
        if shown:
            return
        if line.highlight:
            level = HIGHLIGHT
        elif line.kind in ("message", "action", "notice") or line.kind == "error":
            level = MESSAGES
        else:
            level = EVENTS
        self.activity = max(self.activity, level)

    def remember(self, text: str) -> None:
        """*text* sent: kept for Up, once (the same twice in a row is kept once), the draft forgotten."""
        if text and (not self.history or self.history[-1] != text):
            self.history.append(text)
            del self.history[:-100]
        self.recalled, self.draft = len(self.history), ""


def recall(buffer: Buffer, step: int, current: str) -> str | None:
    """Up (*step* -1) or Down (+1) through *buffer*'s history: the text to show, or None at either end.  The
    line being typed is kept as the draft when Up first leaves it."""
    if buffer.recalled >= len(buffer.history):
        buffer.recalled = len(buffer.history)
        if step < 0:
            buffer.draft = current
    target = buffer.recalled + step
    if target < 0 or target > len(buffer.history):
        return None
    buffer.recalled = target
    return buffer.draft if target == len(buffer.history) else buffer.history[target]


@dataclass
class Completion:
    """Tab pressed again goes on to the next match: what the first Tab found."""

    start: int
    stem: str
    matches: list[str]
    index: int = 0
    #: What follows a nick completed at the line's start (``nick: ``) or elsewhere (``nick ``).
    suffix: str = " "


def complete(text: str, cursor: int, *, nicks: list[str], channels: list[str], fold,
             state: Completion | None = None) -> tuple[str, int, Completion | None]:
    """Tab at *cursor* in *text*: the word before it completed -- a ``/command`` at the start, a ``#channel``,
    else a nick (*nicks* in order: recent speakers first) -- as ``(text, cursor, state)``.  With *state* from
    the Tab before, the next match replaces the last one.  Nothing to complete returns *text* unchanged and
    None."""
    if state is not None and state.matches:
        previous = state.matches[state.index] + state.suffix
        end = state.start + len(previous)
        if text[state.start:end] == previous and cursor == end:
            state.index = (state.index + 1) % len(state.matches)
            replacement = state.matches[state.index] + state.suffix
            text = text[:state.start] + replacement + text[end:]
            return text, state.start + len(replacement), state
    start = cursor
    while start > 0 and text[start - 1] != " ":
        start -= 1
    stem = text[start:cursor]
    if not stem:
        return text, cursor, None
    if start == 0 and stem.startswith("/"):
        pool = ["/" + name for name in COMMANDS]
        suffix = " "
    elif stem[0] in "#&":
        pool, suffix = channels, " "
    else:
        pool, suffix = nicks, (": " if start == 0 else " ")
    wanted = fold(stem)
    matches = []
    for candidate in pool:
        if fold(candidate).startswith(wanted) and candidate not in matches:
            matches.append(candidate)
    if not matches:
        return text, cursor, None
    replacement = matches[0] + suffix
    text = text[:start] + replacement + text[cursor:]
    return text, start + len(replacement), Completion(start, stem, matches, 0, suffix)
