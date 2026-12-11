"""The irc plugin's Help picture, painted by Navigator's ``tools/screenshot.py`` with the plugin loaded
(``scenes(tool)``): written to ``navigator_plugin_irc/docs/en/shots/irc-channel.svg`` and ``.ans``.  Beside
the package, so never in its wheel.  Nothing is connected to: the conversation is made here -- its times local
wall-clock ones, so the picture is the same in every time zone."""

from __future__ import annotations

from datetime import datetime
from typing import Any

#: The channel's conversation: (minute, kind, nick, text).
TALK = [
    (30, "join", "", "You have joined #navigator"),
    (30, "topic", "", "Topic: Navigator, DOS Navigator for today's terminals -- https://navigatorfm.org"),
    (31, "message", "ada", "morning all"),
    (32, "message", "grace", "has anyone tried the IRC plugin yet?"),
    (32, "action", "linus", "raises a hand"),
    (33, "message", "me", "it keeps a tab for each channel, and DCC sends straight from a panel"),
    (34, "message", "grace", "me: and the logs come back when you join again?"),
    (34, "message", "me", "the last lines, yes -- they are plain text under the plugin's data directory"),
    (35, "join", "", "ken (ken@unix.example) has joined"),
    (36, "message", "ada", "\x02nice\x02 -- colours work too: \x0304red\x03, \x0312blue\x03"),
]
MEMBERS = [("ada", "@"), ("grace", "+"), ("linus", ""), ("ken", ""), ("me", "")]


async def _channel(app: Any, tool: Any) -> Any:
    from navigator_plugin_irc.buffers import HIGHLIGHT, MESSAGES, Buffer
    from navigator_plugin_irc.irc_window import IrcWindow
    from navigator_plugin_irc.networks import Network, Server
    from navigator_plugin_irc.session import Channel, Line, Member, Session

    session = Session(Network("Libera.Chat", [Server("irc.libera.chat")], nick="me"))
    session.nick = "me"
    channel = Channel("#navigator", joined=True, topic=TALK[1][3][len("Topic: "):], topic_by="ada")
    channel.members = {nick: Member(nick, marks) for nick, marks in MEMBERS}
    session.channels["#navigator"] = channel
    window = IrcWindow(session=session)
    lines = tuple(Line("#navigator", kind, text, nick=nick, own=nick == "me",
                       highlight=nick != "me" and text.startswith("me:"),
                       time=datetime(2026, 12, 11, 10, minute).astimezone())
                  for minute, kind, nick, text in TALK)
    window.buffers += [Buffer("#navigator", "channel", lines=lines),
                       Buffer("#python", "channel", activity=MESSAGES),
                       Buffer("grace", "query", activity=HIGHLIGHT)]
    app.shell.desktop.open(window)
    tool._placed(app, window, 84, 26)
    window._show(1)
    return window


def scenes(tool: Any) -> list[Any]:
    """The plugin's scenes, made with *tool*'s ``Scene``."""
    return [tool.Scene("irc-channel", lambda app: _channel(app, tool), size=(90, 30))]
