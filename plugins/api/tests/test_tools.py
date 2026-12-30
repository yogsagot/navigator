"""Step four: the panel's Method column and right-click entries, environments, the history window, cURL."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from conftest import IDLE, PACKAGE, Until, plugin_app, run_app
from navkit.events import KeyEvent
from test_send import server  # noqa: F401 -- the local server fixture

from navigator_plugin_api import collection, history, panel, secrets, send
from navigator_plugin_api.bru import Entry
from navigator_plugin_api.environments import Changes, Draft, apply, read
from navigator_plugin_api.request import Request

pytest.importorskip("httpx")


def navigator(where, size=(120, 40)):
    return plugin_app(PACKAGE, size=size, directory=where)


def started(app) -> bool:
    return app.plugins.get("api").state == "started"


def active(app):
    return app.shell.desktop.active_window


@pytest.fixture
def keyring(monkeypatch):
    """A keyring in a dict: what secrets.put keeps, secrets.get finds."""
    kept: dict[tuple[str, str, str], str] = {}

    def put(root, environment, name, value):
        if value:
            kept[str(root), environment, name] = value
        else:
            kept.pop((str(root), environment, name), None)

    monkeypatch.setattr(secrets, "put", put)
    monkeypatch.setattr(secrets, "get", lambda root, environment, name: kept.get((str(root), environment, name)))
    monkeypatch.setattr(secrets, "available", lambda: True)
    return kept


# -- the panel ------------------------------------------------------------------------------------------------


class _Location:
    is_local = True

    def __init__(self, path: Path) -> None:
        self.local = path


class _Entry:
    def __init__(self, name: str, is_dir: bool = False) -> None:
        self.name, self.is_dir, self.extra = name, is_dir, None


def test_the_method_column_reads_each_request_s_head(shop):
    entries = [_Entry("list-users.bru"), _Entry("create-user.bru"), _Entry("folder.bru"), _Entry("notes.txt"),
               _Entry("sub", True)]
    panel.annotate(_Location(shop / "users"), entries)
    assert [panel.column_text(entry) for entry in entries] == ["GET", "POST", "", "", ""]
    assert panel.method_of(shop / "orders" / "upload.bru") == "PUT"
    assert panel.method_of(shop / "missing.bru") == ""


def test_a_panel_s_right_click_on_a_request_offers_the_client(shop):
    from navigator_plugin_api.commands import CopyBruCurl, OpenBru

    class _Menu:
        def __init__(self) -> None:
            self.items = []

        def add_line(self) -> None:
            pass

        def add_item(self, caption, command) -> None:
            self.items.append((caption, command))

    class _Panel:
        def __init__(self, name: str) -> None:
            self.selected = _Entry(name)
            self.location = _Location(shop / "users")

    menu = _Menu()
    panel.add_to_panel_menu(_Panel("list-users.bru"), menu)
    target = str(shop / "users" / "list-users.bru")
    assert [command for _, command in menu.items] == [OpenBru(target), CopyBruCurl(target)]
    other = _Menu()
    panel.add_to_panel_menu(_Panel("folder.bru"), other)
    assert other.items == []


def test_copy_as_curl_from_a_panel_is_the_request_as_written(shop):
    from navigator_plugin_api.commands import CopyBruCurl

    app = navigator(shop)
    copied = []
    run_app(app, [Until(started), lambda a: setattr(a, "copy_to_clipboard", lambda text, **k: copied.append(text)),
                  lambda a: a.spawn(a.run_command(CopyBruCurl(str(shop / "users" / "create-user.bru")))),
                  Until(lambda a: copied, timeout=5.0)])
    assert copied[0].startswith("curl \\\n  -X POST \\\n  '{{baseUrl}}/{{apiVersion}}/users'")
    assert "-u 'admin:{{adminPassword}}'" in copied[0]


# -- environments --------------------------------------------------------------------------------------------


def test_environments_are_read_with_their_secrets_and_written_without(shop, keyring):
    keyring[str(shop), "Local", "token"] = "tok"
    drafts = {draft.name: draft for draft in read(shop)}
    local = drafts["Local"]
    assert local.secret == {"token", "adminPassword"}
    assert {entry.key: entry.value for entry in local.vars} == {
        "baseUrl": "http://localhost:8080", "token": "tok", "adminPassword": ""}
    local.vars = [Entry("baseUrl", "http://localhost:9000"), Entry("token", "new-tok"), Entry("adminPassword", "pw")]
    staging = Draft("Staging", [Entry("baseUrl", "https://staging")], set())
    production = drafts["Production"]
    problems = apply(shop, Changes([local, staging], [production]))
    assert problems == []
    text = (shop / "environments" / "Local.bru").read_text()
    assert "new-tok" not in text and "pw" not in text and "baseUrl: http://localhost:9000" in text
    assert "vars:secret [\n  token,\n  adminPassword\n]" in text  # unchanged: kept as read
    assert keyring[str(shop), "Local", "token"] == "new-tok" and keyring[str(shop), "Local", "adminPassword"] == "pw"
    assert (shop / "environments" / "Staging.bru").is_file()
    assert not (shop / "environments" / "Production.bru").exists()


def test_a_renamed_environment_takes_its_secrets_along(shop, keyring):
    keyring[str(shop), "Local", "token"] = "tok"
    local = {draft.name: draft for draft in read(shop)}["Local"]
    local.name = "Dev"
    assert apply(shop, Changes([local], [])) == []
    assert not (shop / "environments" / "Local.bru").exists() and (shop / "environments" / "Dev.bru").is_file()
    assert (str(shop), "Local", "token") not in keyring and keyring[str(shop), "Dev", "token"] == "tok"


def test_the_environments_box_masks_secrets_and_keeps_what_was_edited(shop, keyring):
    from navigator_plugin_api.environments_dialog import EnvironmentsDialog

    keyring[str(shop), "Local", "token"] = "tok"
    app = navigator(shop)
    seen = {}

    def open_box(app):
        box = EnvironmentsDialog(shop, read(shop))
        seen["box"] = box

        async def run():
            try:
                await box.execute(app)
            except Exception as error:  # noqa: BLE001 -- said by the test
                seen["error"] = error

        app.spawn(run())

    def look(app):
        box = seen["box"]
        seen["names"] = box.names.items
        seen["lines"] = box.variables.lines.items

    def edit(app):
        box = seen["box"]
        box.variables.entries = [*box.variables.entries, Entry("extra", "1")]
        box.names.cursor = 1

    def back(app):
        seen["box"].names.cursor = 0

    # No IDLE while the box is up: a modal box keeps the application busy.
    run_app(app, [Until(started), open_box, Until(lambda a: seen["box"].is_mounted or "error" in seen), look,
                  edit, back, lambda a: seen.update(again=seen["box"].variables.entries),
                  lambda a: seen.update(changes=seen["box"].accept()), KeyEvent("escape")])
    assert seen["names"] == ["Local", "Production"]
    assert seen["lines"] == ["baseUrl: http://localhost:8080", "token: •••", "adminPassword: "]
    assert seen["again"][-1] == Entry("extra", "1")
    assert [draft.name for draft in seen["changes"].drafts] == ["Local", "Production"]


# -- the history window -------------------------------------------------------------------------------------


def test_history_lists_filters_opens_and_deletes(shop, server):  # noqa: F811
    from navigator_plugin_api.commands import ShowHistory
    from navigator_plugin_api.history_window import HistoryWindow
    from navigator_plugin_api.request_window import RequestWindow

    app = navigator(shop)
    seen = {}

    def fill(app):
        for name, path in (("One", "/echo?n=1"), ("Two", "/status/404")):
            request = Request(name=name, url=server + path)
            prepared = send.prepare(request, None)
            history.record(request, prepared, send.Sender(prepared).run())

    def filtered(app):
        window = active(app)
        seen["all"] = list(window.entries.items)
        window.filter.value = "status/404"  # never bare "404": the server's random port may hold it

    run_app(app, [Until(started), fill, lambda a: a.spawn(a.run_command(ShowHistory())),
                  Until(lambda a: isinstance(active(a), HistoryWindow), timeout=5.0), IDLE, filtered,
                  # The filter follows the line through an effect, which runs when the loop next drains its
                  # queue, not when a task ends: wait for the list it leaves.
                  Until(lambda a: len(active(a).entries.items) == 1, timeout=5.0),
                  lambda a: seen.update(two=list(active(a).entries.items), status=active(a).status.text),
                  lambda a: active(a).entries.focus(), KeyEvent("enter"),
                  Until(lambda a: isinstance(active(a), RequestWindow), timeout=5.0), IDLE,
                  lambda a: seen.update(opened=(active(a).url.value, active(a).status.text, active(a).path))])
    assert len(seen["all"]) == 2 and "/status/404" in seen["all"][0] and " 404 " in seen["all"][0]
    assert len(seen["two"]) == 1 and seen["status"] == "1 request"
    url, status, path = seen["opened"]
    assert url == server + "/status/404" and status.startswith("404 Not Found") and path is None


def test_clear_history_empties_it_when_yes_is_pressed(shop, server):  # noqa: F811
    # The question's Yes answers True; the window took "yes" and never cleared.
    from navkit.events import MouseClickEvent

    from navigator_plugin_api.commands import ShowHistory
    from navigator_plugin_api.history_window import HistoryWindow
    from navigator_plugin_api.history_entry import HistoryEntry

    app = navigator(shop)

    def fill(app):
        request = Request(name="One", url=server + "/echo")
        prepared = send.prepare(request, None)
        history.record(request, prepared, send.Sender(prepared).run())

    def yes(app):
        button = app.modal.ok
        ox, oy = button.offset()
        x, y = ox + button.x + 1, oy + button.y
        app.post_event(MouseClickEvent(x=x, y=y, button="left", action="press"))
        app.post_event(MouseClickEvent(x=x, y=y, button="left", action="release"))

    run_app(app, [Until(started), fill, lambda a: a.spawn(a.run_command(ShowHistory())),
                  Until(lambda a: isinstance(active(a), HistoryWindow), timeout=5.0), IDLE,
                  lambda a: active(a).spawn(active(a).clear()),
                  Until(lambda a: type(a.modal).__name__ == "Dialog", timeout=5.0), yes,
                  Until(lambda a: a.modal is None and not active(a).all, timeout=5.0)])
    assert HistoryEntry.count() == 0


def test_history_is_emptied_with_navigator_s_histories(shop, server):  # noqa: F811
    from navkit.hooks import HOOKS

    app = navigator(shop)

    def fill(app):
        request = Request(url=server + "/echo")
        prepared = send.prepare(request, None)
        history.record(request, prepared, send.Sender(prepared).run())

    run_app(app, [Until(started), fill, lambda a: HOOKS.fire("history.cleared", lists=["inputs"]), IDLE])
    assert history.entries() == []


# -- cURL ------------------------------------------------------------------------------------------------------


def test_a_pasted_curl_opens_as_a_new_request_in_the_panel_s_collection(shop):
    from navigator_plugin_api.windows import open_curl

    app = navigator(shop)
    seen = {}

    async def paste(app):
        window = await open_curl(app.shell.desktop, "curl -X POST https://x/items -H 'A: b' -d '{\"k\":1}'",
                                 shop / "users")
        seen.update(method=window.method.value, url=window.url.value, kind=window.body_kind.value,
                    environments=window.environment.choices, path=window.path, root=window.root)

    run_app(app, [Until(started), lambda a: a.spawn(paste(a)), Until(lambda a: "method" in seen, timeout=5.0)])
    assert (seen["method"], seen["url"], seen["kind"]) == ("POST", "https://x/items", "json")
    assert seen["environments"] == ["-", "Local", "Production"] and seen["path"] is None and seen["root"] == shop


def test_copy_as_curl_from_the_window_fills_in_variables_and_auth(shop, server):  # noqa: F811
    from navigator_plugin_api.windows import open_request

    (shop / "environments" / "Local.bru").write_text(f"vars {{\n  baseUrl: {server}\n  token: env-token\n}}\n")
    app = navigator(shop)
    copied = []

    async def go(app):
        window = await open_request(app.shell.desktop, shop / "users" / "list-users.bru", environment="Local")
        app.copy_to_clipboard = lambda text, **k: copied.append(text)
        await window.copy_curl()

    run_app(app, [Until(started), lambda a: a.spawn(go(a)), Until(lambda a: copied, timeout=5.0)])
    assert f"{server}/v1/users?page=1" in copied[0]
    assert "-H 'Authorization: Bearer env-token'" in copied[0] and "-H 'X-Client: users-folder'" in copied[0]


def test_the_menu_has_the_client_s_entries(shop):
    app = navigator(shop)
    seen = {}

    def look(app):
        plugins = next(entry for entry in app.shell.menu.utilities.children
                       if getattr(entry, "text", "").replace("~", "") == "Plugins")
        client = next(entry for entry in plugins.children if getattr(entry, "text", "") == "AP~I~ client")
        seen["items"] = [entry.text for entry in client.children]

    run_app(app, [Until(started), look])
    assert seen["items"] == ["~N~ew request...", "~I~mport cURL...", "Import ~P~ostman...", "Import ~O~penAPI...",
                             "~E~nvironments...", "~H~istory..."]


def test_collection_reads_are_not_touched_by_the_dialog_before_ok(shop):
    before = (shop / "environments" / "Local.bru").read_text()
    drafts = read(shop)
    drafts[0].vars.append(Entry("x", "1"))
    assert (shop / "environments" / "Local.bru").read_text() == before
    assert collection.environments(shop)[0].vars[-1].key != "x"
    assert json.loads((shop / "bruno.json").read_text())["name"] == "Shop API"
