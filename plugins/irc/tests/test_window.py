"""The IRC window in Navigator, against a scripted server: connecting from the menu, typing, tabs, highlights,
the Networks box, closing, the saved desktop."""

from __future__ import annotations

import asyncio
import sys
import types

import pytest
from conftest import PACKAGE, Until, plugin_app, run_app
from fakeserver import FakeServer

from navkit.events import KeyEvent, MouseClickEvent


def navigator(tmp_path, size=(100, 30)):
    return plugin_app(PACKAGE, size=size, directory=tmp_path)


def irc_window(app):
    from navigator_plugin_irc.irc_window import IrcWindow

    return next((window for window in app.shell.desktop.windows() if isinstance(window, IrcWindow)), None)


async def until(test, timeout: float = 5.0) -> None:
    async def wait() -> None:
        while not test():
            await asyncio.sleep(0.02)
    await asyncio.wait_for(wait(), timeout)


def drive(app, body, timeout: float = 20.0) -> None:
    """*body* (``async def body(app, server)``) run on the app's loop against a fresh server once the plugin has
    started; its failure fails the test.  Every IRC window's session is stopped after it."""
    outcome: dict = {}

    async def run() -> None:
        try:
            async with FakeServer() as server:
                await body(app, server)
        except BaseException as error:  # noqa: BLE001 - handed to the test
            outcome["error"] = error
        finally:
            window = irc_window(app)
            if window is not None:
                await window.session.stop()
            outcome["done"] = True

    run_app(app, [Until(lambda a: a.plugins.get("irc").state == "started"), lambda a: a.shell.spawn(run()),
                  Until(lambda a: outcome.get("done"), timeout=timeout)], timeout=timeout + 10)
    if "error" in outcome:
        raise outcome["error"]


async def press(app, *keys: str) -> None:
    for key in keys:
        app.post_event(KeyEvent(key))
        await asyncio.sleep(0.03)


async def type_in(app, text: str) -> None:
    for char in text:
        app.post_event(KeyEvent(char, char=char))
    await asyncio.sleep(0.05)


async def open_test(app, server, nick: str = "me"):
    from navigator_plugin_irc.clients import open_network
    from navigator_plugin_irc.networks import Network, Server

    window = await open_network(app, Network("Test", [Server("127.0.0.1", server.port, tls=False)], nick=nick))
    await server.welcome(nick)
    await until(lambda: window.session.registered)
    return window


async def click(app, widget) -> None:
    """The mouse pressed and let go on *widget* -- once a frame has laid out the box it is in."""
    await asyncio.sleep(0.05)
    ox, oy = widget.offset()
    x, y = ox + widget.x + 1, oy + widget.y
    app.post_event(MouseClickEvent(x=x, y=y, button="left", action="press"))
    app.post_event(MouseClickEvent(x=x, y=y, button="left", action="release"))


async def through_menu(app, *captions: str) -> None:
    """*captions* chosen in turn from Utilities' menu, with Enter, as a user does."""
    names = [entry.text for entry in app.shell.menu.entries()]
    app.shell.menu.open(names.index("~U~tilities"), drop=True)
    for caption in captions:
        def offered() -> bool:
            boxes = getattr(app.modal, "boxes", None)
            return bool(boxes) and caption in [getattr(entry, "text", "") for entry in boxes[-1].entries()]
        await until(offered)  # the submenu dropped by the Enter before
        menu = app.modal.boxes[-1]
        menu.current = [getattr(entry, "text", "") for entry in menu.entries()].index(caption)
        await press(app, "enter")


# -- connecting -------------------------------------------------------------------------------------


def test_connect_from_the_menu_with_a_server_typed_in(tmp_path):
    # Through the menu, as a user does: a handler that awaited its box there never drew it.
    from navigator_plugin_irc.connect_dialog import ConnectDialog

    async def body(app, server):
        await through_menu(app, "Plu~g~ins", "~I~RC client", "~C~onnect...")
        await until(lambda: isinstance(app.modal, ConnectDialog))
        app.modal.server.value = f"127.0.0.1:{server.port}"
        app.modal.nick.value = "tester"
        await click(app, app.modal.ok)
        await server.welcome("tester")
        assert "NICK tester" in server.lines
        window = irc_window(app)
        await until(lambda: window.session.registered)
        assert window.network_name == "127.0.0.1" and window.title == "IRC: 127.0.0.1 (tester)"
        assert window.zoomed and window.session.network.realname  # the settings' real name filled in

    drive(navigator(tmp_path), body)


def test_opening_a_network_again_brings_its_window_forward(tmp_path):
    async def body(app, server):
        from navigator_plugin_irc.clients import open_network

        window = await open_test(app, server)
        again = await open_network(app, window.session.network)
        assert again is window and app.shell.desktop.active_window is window
        assert sum(1 for each in app.shell.desktop.windows() if type(each).__name__ == "IrcWindow") == 1

    drive(navigator(tmp_path), body)


# -- typing ---------------------------------------------------------------------------------------


def test_typing_says_runs_commands_and_recalls(tmp_path):
    async def body(app, server):
        window = await open_test(app, server)
        server.send(":me!u@h JOIN #c", ":irc.test 353 me = #c :me alice", ":irc.test 366 me #c :End")
        await until(lambda: window.buffers[window.current].name == "#c")
        await type_in(app, "hello %Bworld%B")
        await press(app, "enter")
        assert await server.expect("PRIVMSG #c") == "PRIVMSG #c :hello \x02world\x02"
        own = window.buffers[window.current].lines[-1]
        assert own.own and own.nick == "me"
        await type_in(app, "/topic new topic")
        await press(app, "enter")
        assert await server.expect("TOPIC") == "TOPIC #c :new topic"
        await press(app, "up")
        assert window.entry.value == "/topic new topic"
        await press(app, "up")
        assert window.entry.value == "hello %Bworld%B"
        await press(app, "down", "down")
        assert window.entry.value == ""
        await type_in(app, "al")
        await press(app, "tab")
        assert window.entry.value == "alice: "
        window.entry.value = ""
        await type_in(app, "/nosuch thing")
        await press(app, "enter")
        assert await server.expect("NOSUCH") == "NOSUCH thing"

    drive(navigator(tmp_path), body)


def test_a_problem_typed_is_said_in_the_tab(tmp_path):
    async def body(app, server):
        window = await open_test(app, server)
        await type_in(app, "words to no one")
        await press(app, "enter")
        assert window.buffers[0].lines[-1].kind == "error"

    drive(navigator(tmp_path), body)


# -- tabs ------------------------------------------------------------------------------------------


def test_tabs_open_mark_activity_switch_and_close(tmp_path):
    async def body(app, server):
        window = await open_test(app, server)
        server.send(":me!u@h JOIN #a", ":me!u@h JOIN #b")
        await until(lambda: len(window.buffers) == 3)
        assert window.buffers[window.current].name == "#a"  # the first channel comes forward
        server.send(":bob!b@h PRIVMSG #b :news", ":carol!c@h PRIVMSG me :psst")
        await until(lambda: len(window.buffers) == 4)
        captions = [(item.caption, item.marked) for item in window.tabs.items]
        assert captions == [("Test", False), ("#a", False), ("#b", True), ("carol", True)]
        assert window.list_name().startswith("*")
        await press(app, "ctrl+tab")
        assert window.buffers[window.current].name == "#b" and not window.tabs.items[2].marked
        assert window.log.lines[-1].text == "news"
        await press(app, "alt+4")
        assert window.buffers[window.current].name == "carol"
        await press(app, "alt+2", "ctrl+w")
        assert (await server.expect("PART")).startswith("PART #a")
        await until(lambda: len(window.buffers) == 3)
        assert [buffer.name for buffer in window.buffers] == ["", "#b", "carol"]

    drive(navigator(tmp_path), body)


def test_a_draft_stays_with_its_tab(tmp_path):
    async def body(app, server):
        window = await open_test(app, server)
        server.send(":me!u@h JOIN #a", ":me!u@h JOIN #b")
        await until(lambda: len(window.buffers) == 3)
        await type_in(app, "half a thought")
        await press(app, "ctrl+tab")
        assert window.entry.value == ""
        await press(app, "ctrl+shift+tab")
        assert window.entry.value == "half a thought"

    drive(navigator(tmp_path), body)


def test_the_nick_list_follows_the_channel(tmp_path):
    async def body(app, server):
        window = await open_test(app, server)
        server.send(":me!u@h JOIN #c", ":irc.test 353 me = #c :@op +voice me", ":irc.test 366 me #c :End")
        await until(lambda: len(window.nicks.items) == 3)
        assert [(member.marks, member.nick) for member in window.nicks.items] == [("@", "op"), ("+", "voice"),
                                                                                ("", "me")]
        assert window.channel_shown and window.nicks.visible
        server.send(":new!n@h JOIN #c")
        await until(lambda: len(window.nicks.items) == 4)
        await press(app, "alt+1")
        assert not window.channel_shown

    drive(navigator(tmp_path), body)


def test_a_highlight_rings_and_notifies(tmp_path, monkeypatch):
    rang, told = [], []

    async def body(app, server):
        monkeypatch.setattr(type(app), "bell", lambda self: rang.append(True))
        monkeypatch.setattr(type(app.shell), "notify_away", lambda self, title, text: told.append((title, text)))
        window = await open_test(app, server)
        server.send(":me!u@h JOIN #c", ":bob!b@h PRIVMSG #c :plain words", ":bob!b@h PRIVMSG #c :me: look")
        await until(lambda: len(rang) == 1)
        assert told == [("bob -- #c", "me: look")]
        server.send(":bob!b@h PRIVMSG me :private")
        await until(lambda: len(rang) == 2)
        assert window.buffers[-1].activity == 3  # a private message is a highlight, as mIRC has it

    drive(navigator(tmp_path), body)


def test_scrolling_up_stops_following_and_counts_what_arrives(tmp_path):
    async def body(app, server):
        window = await open_test(app, server)
        server.send(":me!u@h JOIN #c", *(f":bob!b@h PRIVMSG #c :line {n}" for n in range(60)))
        await until(lambda: len(window.log.lines) == 61)
        bottom = window.log.scroll
        assert bottom > 0 and window.log.following
        await press(app, "pageup")
        assert window.log.scroll < bottom and not window.log.following
        server.send(":bob!b@h PRIVMSG #c :more")
        await until(lambda: window.log.unseen == 1)
        await press(app, "ctrl+end")
        assert window.log.following and window.log.unseen == 0

    drive(navigator(tmp_path), body)


# -- networks ---------------------------------------------------------------------------------------


@pytest.fixture
def keyring(monkeypatch):
    kept: dict[tuple[str, str], str] = {}
    fake = types.SimpleNamespace(
        get_password=lambda service, account: kept.get((service, account)),
        set_password=lambda service, account, value: kept.__setitem__((service, account), value),
        delete_password=lambda service, account: kept.pop((service, account)),
    )
    monkeypatch.setitem(sys.modules, "keyring", fake)
    monkeypatch.setattr("navigator.lib.drives.credentials.keyring_available", lambda: True)
    return kept


def test_the_networks_box_writes_the_file_and_the_keyring(tmp_path, keyring):
    from navigator_plugin_irc.network_dialog import NetworkDialog
    from navigator_plugin_irc.networks_dialog import NetworksDialog

    async def body(app, server):
        from navigator_plugin_irc import networks
        from navigator_plugin_irc.settings import data_folder

        await through_menu(app, "Plu~g~ins", "~I~RC client", "~N~etworks...")
        await until(lambda: isinstance(app.modal, NetworksDialog))
        await click(app, app.modal.add_button)
        await until(lambda: isinstance(app.modal, NetworkDialog))
        box = app.modal
        box.network_name.value = "Libera"
        box.servers.value = "irc.libera.chat, irc.eu.libera.chat:6667"
        box.nick.value = "me"
        box.sasl.value = "PLAIN"
        box.sasl_password.value = "s3cret"
        box.autojoin.value = "#navigator, #python"
        await click(app, box.ok)
        await until(lambda: isinstance(app.modal, NetworksDialog))
        assert app.modal.names.items == ["Libera"]
        await click(app, app.modal.ok)
        await until(lambda: app.modal is None)
        await until(lambda: (data_folder() / "networks.toml").exists())
        kept = networks.load(data_folder())
        assert [(net.name, net.sasl, net.autojoin) for net in kept] == [("Libera", "plain",
                                                                          ["#navigator", "#python"])]
        assert [str(server) for server in kept[0].servers] == ["irc.libera.chat:+6697", "irc.eu.libera.chat:6667"]
        assert "s3cret" not in (data_folder() / "networks.toml").read_text()
        assert keyring[("navigator-fm", "plugin_irc:Libera:sasl")] == "s3cret"

    drive(navigator(tmp_path), body)


def test_a_network_box_without_a_server_is_refused(tmp_path):
    from navml.widgets.dialog.dialog import Dialog

    from navigator_plugin_irc.network_dialog import NetworkDialog

    async def body(app, server):
        box = NetworkDialog()
        app.shell.spawn(box.execute(app))
        await until(lambda: app.modal is box)
        box.network_name.value = "Nowhere"
        await click(app, box.ok)
        await until(lambda: type(app.modal) is Dialog)
        assert "server" in app.modal.prompt.lower()
        app.modal.close(None)
        await until(lambda: app.modal is box)
        box.close(None)

    drive(navigator(tmp_path), body)


# -- closing and the saved desktop ------------------------------------------------------------------


def test_closing_a_connected_window_asks_and_yes_quits(tmp_path):
    from navml.widgets.dialog.dialog import Dialog

    async def body(app, server):
        window = await open_test(app, server)
        window.request_close()
        await until(lambda: type(app.modal) is Dialog)
        await click(app, app.modal.ok)
        assert (await server.expect("QUIT")).startswith("QUIT")
        await until(lambda: irc_window(app) is None)

    drive(navigator(tmp_path), body)


def test_closing_and_no_keeps_the_window(tmp_path):
    from navml.widgets.dialog.dialog import Dialog

    async def body(app, server):
        window = await open_test(app, server)
        window.request_close()
        await until(lambda: type(app.modal) is Dialog)
        await click(app, app.modal.no)
        await until(lambda: app.modal is None)
        assert irc_window(app) is window and window.session.connected

    drive(navigator(tmp_path), body)


def test_the_saved_desktop_brings_the_tabs_back_and_joins_again(tmp_path):
    async def body(app, server):
        from navigator_plugin_irc.clients import make_window, save_window

        window = await open_test(app, server)
        server.send(":me!u@h JOIN #kept", ":bob!b@h PRIVMSG me :hi")
        await until(lambda: len(window.buffers) == 3)
        state = save_window(window)
        assert state == {"network": "Test", "tabs": [["#kept", "channel"], ["bob", "query"]],
                         "server": f"127.0.0.1:{server.port}", "nick": "me"}
        await window.session.stop()
        window.close()
        await until(lambda: irc_window(app) is None)
        again = await make_window(app.shell.desktop, state)
        app.shell.desktop.open(again)
        await server.connection(2)
        await server.welcome()
        assert await server.expect("JOIN") == "JOIN #kept"
        assert [buffer.name for buffer in again.buffers] == ["", "#kept", "bob"]

    drive(navigator(tmp_path), body)
