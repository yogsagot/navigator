"""What the IRC window does: the session's events turned into tabs and lines, and what is typed sent."""

from __future__ import annotations

from typing import Any

from navkit.bidi import display_width
from navkit.events import KeyEvent
from navkit.i18n import tr
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.tab_strip import TabItem, TabSelected
from navml.widgets.window import Window

from navigator_plugin_irc import commands as typed
from navigator_plugin_irc.buffers import MESSAGES, Buffer, Completion, complete, recall
from navigator_plugin_irc.formatting import strip, typed as with_codes
from navigator_plugin_irc.networks import Network
from navigator_plugin_irc.nick_list import ordered
from navigator_plugin_irc.session import (BufferClosed, BufferOpened, BufferRenamed, DccOffer, Event, Line, ListEntry,
                                          MembersChanged, Session, StateChanged, TopicChanged)


class IrcWindow(Window):
    """One network's window; see the markup."""

    def __init__(self, session: Session | None = None, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.session = session if session is not None else Session(Network("IRC"))
        #: The tabs: the status first, then channels and queries as they open.
        self.buffers: list[Buffer] = [Buffer("", "status")]
        self._completion: Completion | None = None
        #: Whether the session starts once the window is on the desktop (listening, so no line is missed).
        self.start_on_mount = False
        #: DCC chats by their tab's name (``=nick``).
        self.chats: dict[str, Any] = {}
        self._follow_title()

    # -- life -------------------------------------------------------------------------------------

    def mounted(self) -> None:
        super().mounted()
        from navigator_plugin_irc.settings import settings

        found = settings()
        self.log.timestamp = found.timestamp
        self.log.colours = bool(found.colours)
        self.session.listen(self._event)
        for buffer in self.buffers:
            self._reload(buffer)
        self._show(self.current)
        if self.start_on_mount and not self.session.running:
            self.start_on_mount = False
            self.session.start()

    def unmounting(self) -> None:
        self.session.unlisten(self._event)
        super().unmounting()

    def must_ask(self) -> bool:
        return self.session.connected

    async def ask_to_close(self) -> bool:
        app = self.application
        if app is None:
            return True
        answer = await Dialog(title=tr("IRC"), prompt=tr("Leave {network}?").format(network=self.network_name),
                              buttons="yes-no").execute(app)
        return answer is True  # Yes; No is False

    def close(self) -> None:
        """The window gone, the network left with it."""
        app = self.application
        if app is not None and (self.session.running or self.session.connected):
            from navigator_plugin_irc.settings import settings

            app.spawn(self.session.stop(settings().quit_message))
        super().close()

    @property
    def network_name(self) -> str:
        return self.session.network.name

    def list_name(self) -> str:
        busy = any(buffer.activity >= MESSAGES for buffer in self.buffers)
        return ("*" if busy else "") + tr("IRC {network}").format(network=self.network_name)

    def short_name(self) -> str:
        return self.network_name

    # -- the session's events -----------------------------------------------------------------------

    def _find(self, name: str) -> int | None:
        fold = self.session.fold
        wanted = fold(name)
        return next((index for index, buffer in enumerate(self.buffers) if fold(buffer.name) == wanted), None)

    def _event(self, event: Event) -> None:
        if isinstance(event, Line):
            self._line(event)
        elif isinstance(event, BufferOpened):
            index = self._find(event.name)
            if index is None:
                self.buffers.append(Buffer(event.name, event.kind))
                index = len(self.buffers) - 1
                self._reload(self.buffers[index])
            # Asked for (/join, /query), or the first channel while the status is all there is to see.
            if event.focus or (event.kind == "channel" and self._current().kind == "status"):
                self._show(index)
            else:
                self._follow_tabs()
        elif isinstance(event, BufferClosed):
            index = self._find(event.name)
            if index is not None and index > 0:
                del self.buffers[index]
                self._show(min(self.current if self.current < index else self.current - 1, len(self.buffers) - 1),
                           keep=False)
        elif isinstance(event, BufferRenamed):
            index = self._find(event.old)
            if index is not None:
                self.buffers[index].name = event.new
                self._follow_tabs()
                if index == self.current:
                    self._follow_topic()
        elif isinstance(event, MembersChanged):
            if self._current().name and self.session.fold(self._current().name) == self.session.fold(event.channel):
                self._follow_nicks()
        elif isinstance(event, TopicChanged):
            if self.session.fold(self._current().name) == self.session.fold(event.channel):
                self._follow_topic()
        elif isinstance(event, StateChanged):
            self._follow_title()
            self._follow_topic()
        elif isinstance(event, ListEntry):
            text = (tr("End of the channel list") if event.done else
                    f"{event.channel} ({event.users}) {event.topic}".rstrip())
            self._line(Line("", "info", text))
        elif isinstance(event, DccOffer):
            from navigator_plugin_irc.transfers import handle_offer

            self.spawn(handle_offer(self, event.nick, event.argument))

    def _line(self, line: Line) -> None:
        from navigator_plugin_irc.settings import settings

        index = self._find(line.buffer) if line.buffer else 0
        if index is None:
            index = 0
        buffer = self.buffers[index]
        shown = index == self.current
        found = settings()
        buffer.add(line, int(found.scrollback), shown=shown)
        if found.log:
            from navigator_plugin_irc import logs

            logs.writer().write(self.network_name, buffer.name, line)
        if shown:
            self.log.show(buffer.lines)
        else:
            self._follow_tabs()
        private = buffer.kind in ("query", "dcc") and line.kind in ("message", "action")
        if not line.own and (line.highlight or private):
            self._alert(buffer, line)

    def _alert(self, buffer: Buffer, line: Line) -> None:
        """A highlight or a private message: the bell, and a notification while the terminal is behind."""
        from navigator_plugin_irc.settings import settings

        app = self.application
        if app is None:
            return
        found = settings()
        if found.bell:
            app.bell()
        if found.notify:
            where = buffer.name or self.network_name
            shell = getattr(app, "shell", None)
            if shell is not None:
                shell.notify_away(f"{line.nick} -- {where}" if line.nick else where, strip(line.text))

    # -- what is shown ------------------------------------------------------------------------------

    def _current(self) -> Buffer:
        return self.buffers[min(self.current, len(self.buffers) - 1)]

    def _follow_tabs(self) -> None:
        items = []
        for buffer in self.buffers:
            caption = buffer.name or self.network_name
            if buffer.kind == "channel":
                channel = self.session.channel(buffer.name)
                if channel is not None and not channel.joined:
                    caption = f"({caption})"
            items.append(TabItem(caption, marked=buffer.activity >= MESSAGES,
                                 tooltip=tr("A highlight is waiting") if buffer.activity > MESSAGES else ""))
        self.tabs.items = tuple(items)

    def _follow_title(self) -> None:
        session = self.session
        self.title = tr("IRC: {network} ({nick})").format(network=self.network_name, nick=session.nick)
        self.prompt.text = session.nick + ">"
        self.prompt_width = display_width(session.nick) + 2

    def _follow_topic(self) -> None:
        buffer, session = self._current(), self.session
        if buffer.kind == "channel":
            channel = session.channel(buffer.name)
            text = strip(channel.topic) if channel is not None and channel.topic else tr("(no topic)")
            if channel is not None and not channel.joined:
                text = tr("Not in the channel") + " -- " + text
        elif buffer.kind == "query":
            text = tr("Talking with {nick}").format(nick=buffer.name)
        elif not session.connected:
            text = tr("Not connected")
        else:
            server = session.server_name or (session.server.host if session.server else "")
            lag = (" -- " + tr("lag {seconds} s").format(seconds=f"{session.lag:.1f}")) if session.lag is not None \
                else ""
            away = " -- " + tr("away") if session.away else ""
            text = f"{server}{lag}{away}"
        self.topic.text = text

    def _follow_nicks(self) -> None:
        buffer = self._current()
        channel = self.session.channel(buffer.name) if buffer.kind == "channel" else None
        self.nicks.items = ordered(list(channel.members.values()), self.session.support) if channel else ()

    def _show(self, index: int, *, keep: bool = True) -> None:
        """Tab *index* shown, the one left keeping its draft and where its lines were scrolled."""
        index = max(0, min(index, len(self.buffers) - 1))
        if keep and 0 <= self.current < len(self.buffers):
            left = self.buffers[self.current]
            left.draft = self.entry.value
            left.following, left.scroll = self.log.following, self.log.scroll
        self.current = index
        buffer = self.buffers[index]
        buffer.activity = 0
        self.channel_shown = buffer.kind == "channel"
        self.log.show(buffer.lines, follow=buffer.following)
        if not buffer.following:
            self.log.scroll = buffer.scroll
        self.entry.value = buffer.draft
        self.entry.cursor = len(buffer.draft)
        self._completion = None
        self._follow_tabs()
        self._follow_topic()
        self._follow_nicks()

    def step(self, delta: int) -> None:
        self._show((self.current + delta) % len(self.buffers))

    async def on_tab_selected(self, event: TabSelected) -> bool:
        self._show(event.index)
        return True

    # -- typing -------------------------------------------------------------------------------------

    async def on_key(self, event: KeyEvent) -> bool:
        if event.matches("enter"):
            self.send()
        elif event.matches("up", "down"):
            text = recall(self._current(), -1 if event.key == "up" else 1, self.entry.value)
            if text is not None:
                self.entry.value, self.entry.cursor = text, len(text)
        elif event.matches("tab"):
            self._complete()
        elif event.matches("pageup", "pagedown"):
            self.log.scroll_by((-1 if event.key == "pageup" else 1) * max(1, self.log.rows - 1))
        elif event.matches("ctrl+end"):
            self.log.to_bottom()
        elif (number := next((n for n in range(1, 10) if event.matches(f"alt+{n}")), 0)):
            if number <= len(self.buffers):
                self._show(number - 1)
        else:
            return await super().on_key(event)
        return True

    def _complete(self) -> None:
        buffer, session = self._current(), self.session
        nicks = list(buffer.speakers)
        if buffer.kind == "channel":
            channel = session.channel(buffer.name)
            if channel is not None:
                nicks += sorted((member.nick for member in channel.members.values()), key=session.fold)
        elif buffer.kind == "query":
            nicks.append(buffer.name)
        nicks = [nick for nick in nicks if not session.support.same(nick, session.nick)]
        channels = [channel.name for channel in session.channels.values()]
        text, cursor, self._completion = complete(self.entry.value, self.entry.cursor, nicks=nicks,
                                                  channels=channels, fold=session.fold, state=self._completion)
        self.entry.value, self.entry.cursor = text, cursor

    def send(self) -> None:
        """What is typed done: said to the tab, or the ``/command`` carried out."""
        text = self.entry.value
        if not text.strip():
            return
        buffer = self._current()
        buffer.remember(text)
        self.entry.value = ""
        self.entry.cursor = 0
        self._completion = None
        for piece in text.splitlines() or [text]:
            self._do(typed.parse_input(with_codes(piece), buffer.name, self.session.support.chantypes), buffer)

    def _do(self, action: typed.Action | None, buffer: Buffer) -> None:
        if action is None:
            return
        if isinstance(action, typed.Clear):
            buffer.lines = ()
            self.log.show((), follow=True)
        elif isinstance(action, typed.Close):
            self.close_tab()
        elif isinstance(action, typed.Dcc):
            self.spawn(self._dcc(action))
        elif buffer.kind == "dcc" and isinstance(action, typed.Say) and action.target == buffer.name:
            self._chat_say(buffer, action)
        else:
            self.session.do(action, buffer.name)

    def add_line(self, line: Line) -> None:
        """*line* in its tab, as one the session said: what DCC tells."""
        self._line(line)

    # -- logs -------------------------------------------------------------------------------------

    def _reload(self, buffer: Buffer) -> None:
        """*buffer*'s last lines read back from its logs, on a thread, put before what it has."""
        from navigator_plugin_irc.settings import settings

        found = settings()
        if not found.log or buffer.kind == "dcc":
            return
        app = self.application
        if app is None:
            return

        async def read() -> None:
            import asyncio

            from navigator_plugin_irc import logs
            from navigator_plugin_irc.settings import data_folder

            count = min(int(found.scrollback), 500)
            root = await asyncio.to_thread(lambda: data_folder() / "logs")
            earlier = await asyncio.to_thread(logs.tail, root, self.network_name, buffer.name, count,
                                              self.session.nick)
            if buffer.lines:  # what the tab has already been logged meanwhile: only what came before it
                first = buffer.lines[0].time.replace(microsecond=0)
                earlier = [line for line in earlier if line.time < first]
            if not earlier:
                return
            marker = Line(buffer.name, "info", tr("Lines from the log"), time=earlier[-1].time)
            buffer.lines = tuple(earlier) + (marker,) + buffer.lines
            if buffer is self._current():
                self.log.show(buffer.lines)

        app.spawn(read())

    # -- DCC --------------------------------------------------------------------------------------

    def open_chat(self, nick: str) -> Any:
        """A DCC chat's tab (``=nick``) opened and shown; the :class:`~navigator_plugin_irc.dcc.Chat` behind it."""
        from navigator_plugin_irc.dcc import Chat

        name = "=" + nick
        old = self.chats.pop(name, None)
        if old is not None:
            self.spawn(old.close())
        chat = Chat(nick, lambda text: self._chat_line(name, nick, text),
                    lambda why: self._line(Line(name, "info", tr("The chat has ended") + (f": {why}" if why
                                                                                         else ""))))
        self.chats[name] = chat
        self._event(BufferOpened(name, "dcc", True))
        return chat

    def _chat_line(self, name: str, nick: str, text: str) -> None:
        """A line of a DCC chat: ``/me`` (CTCP ACTION) shown as one."""
        from navigator_plugin_irc.protocol import ctcp

        query = ctcp(text)
        if query is not None and query[0] == "ACTION":
            self._line(Line(name, "action", query[1], nick=nick))
        else:
            self._line(Line(name, "message", text, nick=nick))

    def _chat_say(self, buffer: Buffer, action: typed.Say) -> None:
        chat = self.chats.get(buffer.name)
        if chat is None or not chat.connected:
            self._line(Line(buffer.name, "error", tr("The chat is not connected")))
            return
        from navigator_plugin_irc.formatting import strip as plain

        text = f"\x01ACTION {action.text}\x01" if action.action else action.text
        chat.send(text)
        self._line(Line(buffer.name, "action" if action.action else "message", plain(action.text),
                        nick=self.session.nick, own=True))

    async def _dcc(self, action: typed.Dcc) -> None:
        from pathlib import Path

        from navigator_plugin_irc import transfers

        if action.kind == "chat":
            await transfers.offer_chat(self, action.nick)
            return
        path = action.path
        if not path:
            answer = await self._ask(tr("DCC send"), tr("~F~ile to send to {nick}").format(nick=action.nick),
                                     self._panel_file(), "plugin_irc_dcc_file")
            if not answer:
                return
            path = answer
        await transfers.send_file(self, action.nick, Path(path).expanduser())

    def _panel_file(self) -> str:
        """The file under the active panel's cursor, as the place a file to send is looked for first."""
        app = self.application
        manager = getattr(getattr(app, "shell", None), "active_manager", None)
        panel = getattr(manager, "active_panel", None)
        entry = getattr(panel, "selected", None)
        location = getattr(panel, "location", None)
        if entry is None or location is None or not location.is_local or entry.is_dir:
            return ""
        return str(location.local / entry.name)

    # -- the menu's -----------------------------------------------------------------------------

    def close_tab(self) -> None:
        buffer = self._current()
        if buffer.kind == "status":
            self.request_close()
            return
        if buffer.kind == "dcc":
            chat = self.chats.pop(buffer.name, None)
            if chat is not None:
                self.spawn(chat.close())
            self._event(BufferClosed(buffer.name))
            return
        from navigator_plugin_irc.settings import settings

        self.session.close_buffer(buffer.name, settings().quit_message if buffer.kind == "channel" else "")

    async def _ask(self, title: str, caption: str, text: str = "", history: str = "") -> str | None:
        from navigator.widgets.shell.edit_line_dialog import EditLineDialog

        app = self.application
        if app is None:
            return None
        box = EditLineDialog(text, history=history)
        box.title = title
        box.caption = caption
        answer = await box.execute(app)
        return answer.strip() if isinstance(answer, str) and answer.strip() else None

    async def ask_join(self) -> None:
        name = await self._ask(tr("Join channel"), tr("~C~hannel (and key)"), "#", "plugin_irc_join")
        if name:
            self._do(typed.parse_input("/join " + name, self._current().name), self._current())

    async def ask_query(self) -> None:
        nick = await self._ask(tr("Open query"), tr("~N~ick"), self.nicks.nick if self.channel_shown else "",
                               "plugin_irc_nick")
        if nick:
            self.session.do(typed.Query(nick.split()[0]), self._current().name)

    async def ask_nick(self) -> None:
        nick = await self._ask(tr("Change nick"), tr("~N~ew nick"), self.session.nick, "plugin_irc_own_nick")
        if nick:
            self.session.do(typed.Nick(nick.split()[0]), self._current().name)

    async def toggle_away(self) -> None:
        if self.session.away:
            self.session.do(typed.Away(""), self._current().name)
            return
        text = await self._ask(tr("Away"), tr("~M~essage"), tr("Away"), "plugin_irc_away")
        if text:
            self.session.do(typed.Away(text), self._current().name)

    def reconnect(self) -> None:
        async def again() -> None:
            if self.session.running:
                await self.session.stop()
            self.session.start()

        self.spawn(again())

    async def disconnect(self) -> None:
        from navigator_plugin_irc.settings import settings

        await self.session.stop(settings().quit_message)
        self._line(Line("", "info", tr("Disconnected")))

    def list_channels(self) -> None:
        self.session.do(typed.List(), "")

    def query_nick(self) -> None:
        if self.channel_shown and self.nicks.nick:
            self.session.do(typed.Query(self.nicks.nick), self._current().name)

    def whois_nick(self) -> None:
        nick = self.nicks.nick if self.channel_shown else (self._current().name if self._current().kind == "query"
                                                           else "")
        if nick:
            self.session.do(typed.Whois(nick), self._current().name)

    # -- the saved desktop ----------------------------------------------------------------------

    def saved_state(self) -> dict[str, Any]:
        """What a saved desktop keeps: the network and its tabs, not their lines."""
        network = self.session.network
        state: dict[str, Any] = {"network": network.name,
                                 "tabs": [[buffer.name, buffer.kind] for buffer in self.buffers[1:]]}
        if network.servers:
            server = network.servers[0]
            state["server"] = f"{server.host}:{'+' if server.tls else ''}{server.port}"
            state["nick"] = network.nick
        return state
