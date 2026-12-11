"""The request window: opened on a ``.bru``, edited, sent, saved; New request; the saved desktop."""

from __future__ import annotations

import json

import pytest

from conftest import IDLE, PACKAGE, Until, plugin_app, run_app
from navigator.testing import Sandbox
from navkit.events import KeyEvent, MouseClickEvent
from test_send import server  # noqa: F401 -- the local server fixture

from navigator_plugin_api import bru, history
from navigator_plugin_api.bru import Entry

pytest.importorskip("httpx")


def navigator(where, size=(120, 40)):
    return plugin_app(PACKAGE, size=size, directory=where)


def started(app) -> bool:
    return app.plugins.get("api").state == "started"


def window(app):
    from navigator_plugin_api.request_window import RequestWindow

    found = app.shell.desktop.active_window
    return found if isinstance(found, RequestWindow) else None


def opening(path, environment=""):
    from navigator_plugin_api.windows import open_request

    return [Until(started), lambda a: a.shell.spawn(open_request(a.shell.desktop, path, environment=environment)),
            Until(lambda a: window(a) is not None, timeout=5.0), IDLE]


def pointed_at(shop, server_url):  # noqa: F811
    """The Local environment sent to the test server."""
    local = shop / "environments" / "Local.bru"
    local.write_text(f"vars {{\n  baseUrl: {server_url}\n  token: env-token\n}}\n")


def test_a_request_is_shown_in_its_window(shop):
    app = navigator(shop)
    seen = {}

    def look(app):
        w = window(app)
        seen.update(method=w.method.value, url=w.url.value, query=w.query_pane.entries,
                    headers=w.headers_pane.entries, kind=w.body_kind.value, mode=w.auth_mode.value,
                    environments=w.environment.choices, title=w.title, modified=w.modified,
                    focus=app.focused is w.url.entry)

    run_app(app, [*opening(shop / "users" / "list-users.bru"), look])
    assert seen["method"] == "GET" and seen["url"] == "{{baseUrl}}/{{apiVersion}}/users?page=1"
    assert seen["query"] == [Entry("page", "1"), Entry("limit", "50", enabled=False)]
    assert seen["headers"] == [Entry("X-Debug", "1", enabled=False)]
    assert (seen["kind"], seen["mode"]) == ("none", "inherit")
    assert seen["environments"] == ["-", "Local", "Production"]
    assert seen["title"] == "List users -- list-users.bru" and seen["modified"] is False
    assert seen["focus"] is True


def test_sent_its_answer_is_shown_and_kept_in_the_history(shop, server):  # noqa: F811
    pointed_at(shop, server)
    app = navigator(shop)
    seen = {}

    def look(app):
        w = window(app)
        seen.update(status=w.status.text, headers=w.response_headers.items,
                    viewer=w.response_viewer.path, kept=[(e.method, e.status) for e in history.entries()])
        seen["body"] = json.loads(w.response.body)

    run_app(app, [*opening(shop / "users" / "list-users.bru", "Local"),
                  lambda a: window(a).url.entry.focus(), KeyEvent("enter", ctrl=True),
                  Until(lambda a: window(a).response is not None, timeout=10.0), IDLE, look])
    assert seen["status"].startswith("200 OK · ")
    assert seen["body"]["path"] == "/v1/users" and seen["body"]["headers"]["authorization"] == "Bearer env-token"
    assert seen["body"]["headers"]["x-client"] == "users-folder"
    assert "x-echo: yes" in seen["headers"]  # as httpx gives them: names in lower case
    assert seen["viewer"].name == "response.json"
    assert seen["kept"] == [("GET", 200)]


def test_a_failed_request_is_said(shop):
    app = navigator(shop)
    seen = {}
    run_app(app, [*opening(shop / "users" / "list-users.bru"),
                  lambda a: setattr(window(a).url, "value", "http://127.0.0.1:9/x"),
                  lambda a: window(a).send(),
                  Until(lambda a: window(a).status.text.startswith("Failed"), timeout=10.0),
                  lambda a: seen.update(status=window(a).status.text)])
    assert seen["status"].startswith("Failed: ")


def test_the_url_and_the_params_page_follow_each_other(shop):
    app = navigator(shop)
    seen = {}

    def edit_url(app):
        window(app).url.value = "https://x/items?a=1&b=two"

    def toggle_first(app):
        pane = window(app).query_pane
        pane.lines.cursor = 0
        pane.toggle_entry()

    run_app(app, [*opening(shop / "users" / "list-users.bru"), edit_url, IDLE,
                  lambda a: seen.update(query=window(a).query_pane.entries),
                  toggle_first, IDLE, lambda a: seen.update(url=window(a).url.value)])
    assert seen["query"] == [Entry("a", "1"), Entry("b", "two"), Entry("limit", "50", enabled=False)]
    assert seen["url"] == "https://x/items?b=two"


def test_each_body_kind_keeps_its_text_and_saving_keeps_the_scripts(shop):
    path = shop / "users" / "create-user.bru"
    before = path.read_text()
    app = navigator(shop)
    seen = {}

    def switch(kind):
        def do(app):
            window(app).body_kind.value = kind
        return do

    run_app(app, [*opening(path), lambda a: seen.update(json=window(a).body_editor.visible),
                  switch("form-urlencoded"), IDLE,
                  lambda a: seen.update(form=window(a).form_pane.visible and not window(a).body_editor.visible),
                  switch("json"), IDLE,
                  lambda a: seen.update(text="\n".join(window(a).body_editor.document.lines)),
                  lambda a: setattr(window(a).url, "value", "{{baseUrl}}/v2/users"), IDLE,
                  lambda a: seen.update(modified=window(a).modified),
                  lambda a: window(a).url.entry.focus(), KeyEvent("f2"), Until(lambda a: not window(a).modified, timeout=5.0)])
    assert seen["json"] is True and seen["form"] is True
    assert seen["text"] == '{\n  "name": "Ada",\n  "region": "{{region}}"\n}'
    assert seen["modified"] is True
    after = path.read_text()
    assert after == before.replace("{{baseUrl}}/{{apiVersion}}/users", "{{baseUrl}}/v2/users")
    assert bru.loads(after).text("docs") == "Creates a user.\n\nNeeds an admin password."


def test_enter_on_a_bru_opens_it_and_not_a_collection_s_own(shop):
    from navigator_plugin_api import open_bru

    app = navigator(shop)
    seen = {}

    async def enter(app, path, key):
        seen[key] = await open_bru(app.manager, path)

    run_app(app, [Until(started), lambda a: a.shell.spawn(enter(a, shop / "collection.bru", "collection")),
                  IDLE, lambda a: a.shell.spawn(enter(a, shop / "environments" / "Local.bru", "environment")),
                  IDLE, lambda a: a.shell.spawn(enter(a, shop / "orders" / "upload.bru", "request")),
                  Until(lambda a: window(a) is not None, timeout=5.0),
                  lambda a: seen.update(title=window(a).title)])
    assert seen["collection"] is False and seen["environment"] is False and seen["request"] is True
    assert seen["title"] == "Upload invoice -- upload.bru"


def test_new_request_makes_a_collection_and_opens_it(tmp_path):
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog
    from navigator_plugin_api.commands import NewRequest

    folder = tmp_path / "fresh"
    folder.mkdir()
    app = navigator(folder)
    seen = {}

    def answer(app):
        box = app.modal
        box.line.value = "Ping it"

    run_app(app, [Until(started), lambda a: a.shell.spawn(a.run_command(NewRequest())),
                  Until(lambda a: isinstance(a.modal, EditLineDialog), timeout=5.0), answer, KeyEvent("enter"),
                  Until(lambda a: window(a) is not None, timeout=5.0),
                  lambda a: seen.update(title=window(a).title)])
    assert (folder / "bruno.json").is_file()
    made = bru.loads((folder / "Ping it.bru").read_text())
    assert made.value("meta", "name") == "Ping it" and made.value("meta", "seq") == "1"
    assert seen["title"] == "Ping it -- Ping it.bru"


@pytest.mark.parametrize("caption, box", [
    ("~N~ew request...", "EditLineDialog"),
    ("~I~mport cURL...", "EditLineDialog"),
    ("Import ~P~ostman...", "EditLineDialog"),
    ("Import ~O~penAPI...", "EditLineDialog"),
    ("~E~nvironments...", "EnvironmentsDialog"),
])
def test_each_menu_entry_shows_its_box(shop, caption, box):
    # Chosen from the menu, a command runs inside the menu's own key handling: a handler that awaited its box
    # there never drew it, and the menu closed on nothing (New request did, until it only started the work).
    def drop_utilities(app):
        names = [entry.text for entry in app.shell.menu.entries()]
        app.shell.menu.open(next(i for i, name in enumerate(names) if name == "~U~tilities"), drop=True)

    def point(text):
        def choose(app):
            menu = app.modal.boxes[-1]
            menu.current = [getattr(entry, "text", "") for entry in menu.entries()].index(text)
        return choose

    app = navigator(shop)
    run_app(app, [Until(started), drop_utilities, IDLE,
                  point("Plu~g~ins"), KeyEvent("enter"), IDLE, point("AP~I~ client"), KeyEvent("enter"), IDLE,
                  point(caption), KeyEvent("enter"),
                  Until(lambda a: type(a.modal).__name__ == box, timeout=5.0), lambda a: a.modal.close(None)])


def click(widget):
    """The mouse pressed and let go on *widget*, as a user clicks a button."""
    def press(app):
        ox, oy = widget(app).offset()
        x, y = ox + widget(app).x + 1, oy + widget(app).y
        app.post_event(MouseClickEvent(x=x, y=y, button="left", action="press"))
        app.post_event(MouseClickEvent(x=x, y=y, button="left", action="release"))
    return press


@pytest.mark.parametrize("button, closes, saves", [("ok", True, True), ("no", True, False), ("cancel", False, False)])
def test_closing_a_changed_request_does_what_the_answer_says(shop, button, closes, saves):
    # The question's buttons answer True, False and None; the window took "yes"/"no" and stayed open on both.
    path = shop / "users" / "list-users.bru"
    before = path.read_text()
    app = navigator(shop)
    seen = {}

    def change(app):
        window(app).url.value = "{{baseUrl}}/users?page=2"

    def asked(app):
        return type(app.modal).__name__ == "Dialog"

    run_app(app, opening(path) + [change, KeyEvent("escape"), Until(asked, timeout=5.0),
                                  click(lambda a: getattr(a.modal, button)),
                                  Until(lambda a: a.modal is None and (window(a) is None) == closes, timeout=5.0),
                                  lambda a: seen.update(open=window(a) is not None)])
    assert seen["open"] is not closes
    assert ("page=2" in path.read_text()) is saves
    if not saves:
        assert path.read_text() == before


def test_a_request_saved_nowhere_asks_before_it_closes(shop):
    # A pasted cURL (or a request out of History) has no file: closed untouched, it was lost without a word.
    from navigator_plugin_api.windows import open_curl

    app = navigator(shop)
    seen = {}
    run_app(app, [Until(started), lambda a: a.shell.spawn(open_curl(a.shell.desktop, "curl http://example.org/x", shop)),
                  Until(lambda a: window(a) is not None, timeout=5.0), IDLE, KeyEvent("escape"),
                  Until(lambda a: type(a.modal).__name__ == "Dialog", timeout=5.0),
                  lambda a: seen.update(asked=window(a) is not None and not window(a).modified),
                  click(lambda a: a.modal.no), Until(lambda a: a.modal is None and window(a) is None, timeout=5.0)])
    assert seen["asked"]


def test_what_is_saved_nowhere_is_offered_the_plugin_s_data_directory(tmp_path):
    # Outside any collection, Save request as and Save response as offered Navigator's working directory.
    from navigator.settings import data_dir
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog
    from navigator_plugin_api.send import Response
    from navigator_plugin_api.windows import open_curl

    loose = tmp_path / "loose"
    loose.mkdir()
    seen = {}

    def offered(key):
        def note(app):
            seen[key] = app.modal.line.value
            app.modal.close(None)
        return note

    def answered(app):
        window(app).show_response(Response(status=200, reason="OK", http_version="HTTP/1.1",
                                           headers=[("Content-Type", "application/json")], body=b"{}", truncated=False,
                                           elapsed=0.01, url="http://example.org/x"))

    with Sandbox(tmp_path / "sandbox"):
        app = navigator(loose)
        run_app(app, [Until(started), lambda a: a.shell.spawn(open_curl(a.shell.desktop, "curl http://example.org/x", None)),
                      Until(lambda a: window(a) is not None, timeout=5.0), IDLE,
                      KeyEvent("f2"), Until(lambda a: isinstance(a.modal, EditLineDialog), timeout=5.0), offered("request"),
                      Until(lambda a: a.modal is None, timeout=5.0), answered, IDLE,
                      KeyEvent("shift+f2"), Until(lambda a: isinstance(a.modal, EditLineDialog), timeout=5.0),
                      offered("response"), Until(lambda a: a.modal is None, timeout=5.0)])
        home = data_dir() / "plugin-data" / "api"
    assert seen["request"] == str(home / "requests" / "request.bru")
    assert seen["response"].startswith(str(home / "responses") + "/")
    assert str(tmp_path / "sandbox") in str(home)


def test_the_saved_desktop_keeps_a_request_window(shop):
    from navigator_plugin_api import make_window, save_window

    app = navigator(shop)
    seen = {}

    async def again(app):
        state = save_window(window(app))
        made = await make_window(app.shell.desktop, state)
        seen.update(state=state, made=made.path, environment=made.environment.value)

    run_app(app, [*opening(shop / "users" / "list-users.bru", "Production"), lambda a: a.shell.spawn(again(a)),
                  Until(lambda a: "made" in seen, timeout=5.0)])
    assert seen["state"] == {"path": str(shop / "users" / "list-users.bru"), "environment": "Production"}
    assert seen["made"] == shop / "users" / "list-users.bru" and seen["environment"] == "Production"
