"""What the request window does: a request shown, edited, sent, saved, and its answer shown.

The window is made from what was read on a thread
(:func:`navigator_plugin_api.windows.open_request`):
the request, the file it came from (written back into, so what the window
does not show is kept), and the collection's environments.  Its controls are
filled from the request (:meth:`RequestWindow.show_request`) and read back
into one (:meth:`RequestWindow.current_request`); it is modified while that
differs from what was last read or saved.

Two things follow each other: the URL's query and the *Params* page (Bruno
keeps the query on the URL line and lists it there too) -- a page change
writes the URL's query, a URL change reads it, lines not sent kept -- and the
body's kind and the editor or form under it, each kind's text kept while
another is chosen, as is each auth mode's fields.

Sending prepares and sends on a thread (``navml.background``), and only the
newest answer is shown: status line, body in the embedded viewer (named by its
content type, so JSON is coloured and Markdown or HTML rendered), headers.
Each one sent goes into the history.
"""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl

from navkit.i18n import tr, tr_n
from navkit.reactive import effect
from navml.background import Background, Outcome
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window import Window

from navigator.lib import highlight
from navigator.lib.editor.document import Document
from navigator.lib.viewer import MemorySource
from navigator_plugin_api import collection, history, send
from navigator_plugin_api.bru import BruFile, Entry
from navigator_plugin_api.entry_pane import EntriesChanged
from navigator_plugin_api.responses import human, response_name
from navigator_plugin_api.request import AUTH_FIELDS, AUTH_MODES, BODY_KINDS, METHODS, TEXT_BODIES, Request, to_bru
from navigator_plugin_api.settings import data_folder, options, settings

#: Where requests are sent: each window's own, the newest kept.
_SENDER = Background("nav-api-send", workers=2)
#: The environment's choice for none.
NO_ENVIRONMENT = "-"
#: Each body kind's file type for the editor's colours.
BODY_TYPES = {"json": "json", "xml": "xml", "text": highlight.NONE}
#: The environment last chosen in each collection, this session.
CHOSEN: dict[str, str] = {}


class RequestWindow(Window):
    """One request: what is sent, and what came back (see the module's documentation)."""

    def __init__(self, request: Request | None = None, *, path: Path | None = None, file: BruFile | None = None,
                 root: Path | None = None, environments: list[collection.Environment] | None = None,
                 environment: str = "", **kwargs: Any) -> None:
        """*request* read from *path* (*file*, written back into) in the
        collection at *root*, with its *environments* -- all read on a thread
        (:func:`navigator_plugin_api.windows.open_request`); *environment* the one chosen."""
        super().__init__(**kwargs)
        self.path = path
        self.file = file
        self.root = root
        self.environments = environments or []
        self.response: send.Response | None = None
        self._saved = Request()
        self._sender: send.Sender | None = None
        self._sends = 0
        self._kind = "none"
        self._mode = "none"
        self._request = request or Request(name=tr("New request"))
        self.method.choices = [method.upper() for method in METHODS]
        self.body_kind.choices = list(BODY_KINDS)
        self.auth_mode.choices = list(AUTH_MODES)
        self.environment.choices = [NO_ENVIRONMENT, *(env.name for env in self.environments)]
        self.environment.value = environment or CHOSEN.get(str(self.root), NO_ENVIRONMENT)
        self.query_pane.noun = "parameter"
        # The URL's line itself: a Field is a layout, which takes no keyboard.
        self.first_focus = self.url.entry
        self.show_request(self._request)
        self._saved = self.current_request()
        self.status.text = tr("Ctrl+Enter sends the request")

    def mounted(self) -> None:
        super().mounted()
        effect(self, RequestWindow._follow_kind)
        effect(self, RequestWindow._follow_mode)
        effect(self, RequestWindow._follow_url)
        effect(self, RequestWindow._follow_title)

    # -- the request, shown and read back ---------------------------------------------

    def show_request(self, request: Request) -> None:
        """*request* in the controls."""
        self._request = request
        self.method.value = request.method.upper()
        self.url.value = request.url
        self.query_pane.entries = request.query
        self.headers_pane.entries = request.headers
        self.vars_pane.entries = request.vars
        self._kind = request.body_kind
        self.body_kind.value = request.body_kind
        self._load_body(request.body_kind)
        self._mode = request.auth_mode
        self.auth_mode.value = request.auth_mode
        self._load_auth(request.auth_mode)

    def _load_body(self, kind: str) -> None:
        self.text_body = kind in TEXT_BODIES
        self.form_body = kind in ("form-urlencoded", "multipart-form")
        if self.text_body:
            text = self._request.body_text.get(kind, "")
            self.body_editor.use_document(None, Document.from_bytes(text.encode("utf-8"), "utf-8"))
            self.body_editor.file_type = BODY_TYPES.get(kind, "")
        elif self.form_body:
            self.form_pane.entries = self._request.body_entries.get(kind, [])

    def _keep_body(self, kind: str) -> None:
        """What the body page shows now kept as *kind*'s."""
        if kind in TEXT_BODIES:
            self._request.body_text[kind] = "\n".join(self.body_editor.document.lines)
        elif kind in ("form-urlencoded", "multipart-form"):
            self._request.body_entries[kind] = self.form_pane.entries

    def _load_auth(self, mode: str) -> None:
        fields = self._request.auth.get(mode)
        if fields is None and mode in AUTH_FIELDS:
            fields = {key: ("header" if key == "placement" else
                            "client_credentials" if key == "grant_type" else "") for key in AUTH_FIELDS[mode]}
        self.auth_pane.entries = [Entry(key, value) for key, value in (fields or {}).items()]
        self.auth_pane.visible = mode in AUTH_FIELDS

    def _keep_auth(self, mode: str) -> None:
        if mode in AUTH_FIELDS:
            self._request.auth[mode] = {entry.key: entry.value for entry in self.auth_pane.entries}

    def current_request(self) -> Request:
        """The request as the controls have it now."""
        self._keep_body(self._kind)
        self._keep_auth(self._mode)
        base = self._request
        method = self.method.value.strip().lower()
        return Request(
            name=base.name, seq=base.seq, method=method if method in METHODS else base.method, url=self.url.value,
            query=self.query_pane.entries, path_params=list(base.path_params), headers=self.headers_pane.entries,
            body_kind=self._kind, body_text=dict(base.body_text), body_entries=dict(base.body_entries),
            auth_mode=self._mode, auth={mode: dict(fields) for mode, fields in base.auth.items()},
            vars=self.vars_pane.entries, docs=base.docs)

    @property
    def modified(self) -> bool:
        """Whether the request differs from what was last read or saved."""
        return self.current_request() != self._saved

    def must_ask(self) -> bool:
        """Changed since read or saved, or saved nowhere yet -- a pasted cURL, a request out of History:
        closing would lose it."""
        return self.modified or self.path is None

    async def ask_to_close(self) -> bool:
        app = self.application
        if app is None:
            return True
        answer = await Dialog(title=tr("Request"), prompt=tr("The request has been changed. Save it?"),
                              buttons="yes-no-cancel").execute(app)
        if answer is True:  # Yes; No is False, Cancel None
            return await self.save()
        return answer is False

    # -- what follows what -------------------------------------------------------------

    def _follow_kind(self) -> None:
        kind = self.body_kind.value
        if kind == self._kind or kind not in BODY_KINDS:
            return
        self._keep_body(self._kind)
        self._kind = kind
        self._load_body(kind)

    def _follow_mode(self) -> None:
        mode = self.auth_mode.value
        if mode == self._mode or mode not in AUTH_MODES:
            return
        self._keep_auth(self._mode)
        self._mode = mode
        self._load_auth(mode)

    def _follow_url(self) -> None:
        """The URL edited: its query read into *Params*, the lines not sent kept."""
        url = self.url.value
        _base, sep, query = url.partition("?")
        found = [Entry(key, value) for key, value in parse_qsl(query, keep_blank_values=True)] if sep else []
        entries = self.query_pane.entries  # not reactive: read without depending on it
        kept = [entry for entry in entries if not entry.enabled]
        if [entry for entry in entries if entry.enabled] != found:
            self.query_pane.entries = found + kept

    async def on_entries_changed(self, event: EntriesChanged) -> bool:
        """*Params* changed: the URL's query written from its lines sent."""
        if event.pane is self.query_pane:
            base = self.url.value.partition("?")[0]
            sent = [f"{entry.key}={entry.value}" if entry.value or entry.key else "" for entry in
                    self.query_pane.entries if entry.enabled]
            self.url.value = base + ("?" + "&".join(sent) if sent else "")
        return True

    def _follow_title(self) -> None:
        name = self._request.name
        where = f" -- {self.path.name}" if self.path is not None else ""
        self.title = f"{name}{where}"

    # -- sending -------------------------------------------------------------------------

    def chosen_environment(self) -> collection.Environment | None:
        """The environment chosen, or None."""
        name = self.environment.value
        if self.root is not None:
            CHOSEN[str(self.root)] = name
        return next((env for env in self.environments if env.name == name), None)

    def send(self) -> None:
        """*Send*: the request prepared and sent on a thread; its answer shown when it lands."""
        missing = send.available()
        if missing:
            self.status.text = missing
            return
        request = self.current_request()
        environment = self.chosen_environment()
        self._sends += 1
        number = self._sends
        if self._sender is not None:
            self._sender.stop()
        sender_box: list[send.Sender] = []
        sending_options = options()

        def work() -> tuple[send.Prepared, send.Response]:
            prepared = send.prepare(request, self.path, environment)
            sender = send.Sender(prepared, sending_options)
            sender_box.append(sender)
            self._sender = sender
            return prepared, sender.run()

        self.status.text = tr("Sending {method} {url}...").format(method=request.method.upper(), url=request.url)
        _SENDER.run(self, work, done=lambda outcome: self._sent(number, request, outcome, sender_box))

    def _sent(self, number: int, request: Request, outcome: Outcome, senders: list[send.Sender]) -> None:
        if number != self._sends:
            return
        self._sender = None
        sender = senders[0] if senders else None
        if outcome.error is not None:
            error = outcome.error
            self.status.text = (tr("Stopped") if isinstance(error, send.Stopped)
                                else tr("Failed: {why}").format(why=error))
            if sender is not None and not isinstance(error, send.Stopped):
                self._remember(request, sender.prepared, None, str(error))
            return
        prepared, response = outcome.value
        self.show_response(response)
        note = ", ".join(prepared.missing)
        self.missing_note.text = tr("Not set: {names}").format(names=note) if note else ""
        self._remember(request, prepared, response, "")

    def _remember(self, request: Request, prepared: send.Prepared, response: send.Response | None,
                  error: str) -> None:
        try:
            history.record(request, prepared, response, path=self.path, error=error,
                           limit=int(settings().history_limit))
        except Exception as exc:  # the history is a convenience: never the request's failure
            from navkit.hooks import HOOKS

            HOOKS.report(exc, "plugin api: history")

    def stop(self) -> None:
        """*Stop*: the request under way ended."""
        if self._sender is not None:
            self._sender.stop()

    def show_response(self, response: send.Response) -> None:
        """*response* in the lower half."""
        self.response = response
        parts = [f"{response.status} {response.reason}".strip(), f"{response.elapsed * 1000:.0f} ms",
                 human(response.size)]
        if response.truncated:
            parts.append(tr("cut short"))
        if response.redirects:
            parts.append(tr_n("{n} redirect", "{n} redirects", response.redirects))
        self.status.text = " · ".join(parts)
        body = response.body
        pretty = send.pretty_json(body) if "json" in response.content_type else None
        if pretty is not None:
            body = pretty.encode("utf-8")
        name = response_name(response)
        self.response_viewer.open(Path(name), source=MemorySource(body, name))
        self.response_headers.items = [f"{key}: {value}" for key, value in response.headers]

    async def copy_curl(self) -> None:
        """*Copy as cURL*: the request as it would go out -- variables filled in,
        inherited headers and the auth added -- as a ``curl`` command on the clipboard."""
        from navigator_plugin_api import auth, curl

        app = self.application
        if app is None:
            return
        request, environment = self.current_request(), self.chosen_environment()
        prepared = await asyncio.to_thread(send.prepare, request, self.path, environment)
        headers = list(prepared.headers)
        query: list[tuple[str, str]] = []
        try:
            token = auth.TOKENS.get(auth.token_key(prepared.auth)) if prepared.auth_mode == "oauth2" else None
            if prepared.auth_mode != "oauth2" or token is not None:
                auth.apply(prepared.auth_mode, prepared.auth, headers, query, token=token)
        except auth.AuthError:
            pass
        url = prepared.url
        if query:
            from urllib.parse import urlencode, urlsplit

            url += ("&" if urlsplit(url).query else "?") + urlencode(query)
        command = curl.export(request, url=url, headers=headers, body=prepared.content)
        app.copy_to_clipboard(command)
        self.status.text = tr("Copied as cURL")

    async def edit_environments(self) -> None:
        """*Environments*: the box on this request's collection; the choices read again after."""
        from navigator_plugin_api.windows import edit_environments

        app = self.application
        if app is None:
            return
        if self.root is None:
            self.status.text = tr("This request is in no collection")
            return
        if await edit_environments(app, self.root):
            await self.reload_environments()

    async def reload_environments(self) -> None:
        """The collection's environments read again, the one chosen kept when it is still there."""
        if self.root is None:
            return
        self.environments = await asyncio.to_thread(collection.environments, self.root)
        chosen = self.environment.value
        self.environment.choices = [NO_ENVIRONMENT, *(env.name for env in self.environments)]
        names = {env.name for env in self.environments}
        self.environment.value = chosen if chosen in names else NO_ENVIRONMENT

    # -- the response elsewhere ------------------------------------------------------------

    def _desktop(self) -> Any:
        return getattr(getattr(self.application, "shell", None), "desktop", None)

    def view_response(self) -> None:
        """F3: the response's body in a viewer window of its own."""
        from navigator.widgets.viewer.file_window.file_window import FileWindow

        desktop, response = self._desktop(), self.response
        if desktop is None or response is None:
            return
        name = response_name(response)
        desktop.open(FileWindow(Path(name), source=MemorySource(response.body, name)))

    def response_tree(self) -> None:
        """Shift+F3: a JSON body as F3's data tree."""
        from navigator.lib.viewer import structured
        from navigator.widgets.viewer.struct_window.struct_window import StructWindow

        desktop, response = self._desktop(), self.response
        if desktop is None or response is None:
            return
        try:
            value = json.loads(response.body)
        except (ValueError, UnicodeDecodeError):
            self.status.text = tr("The response is not JSON")
            return
        desktop.open(StructWindow(structured.from_python(value), Path(response_name(response)), "json",
                                  kind_name="JSON"))

    async def save_response(self) -> bool:
        """Shift+F2: the response's body written to a file, named in a box."""
        from navigator.widgets.shell.edit_line_dialog import EditLineDialog

        app, response = self.application, self.response
        if app is None or response is None:
            return False
        if self.path is not None:
            folder = self.path.parent
        else:
            folder = await asyncio.to_thread(data_folder, "responses")
        box = EditLineDialog(str(folder / response_name(response)), history="plugin_api_response")
        box.title = tr("Save response as")
        chosen = await box.execute(app)
        if not chosen:
            return False
        return await self._write(Path(chosen).expanduser(), response.body, "api response")

    # -- saving ----------------------------------------------------------------------------

    async def save(self) -> bool:
        """F2: the request written to its ``.bru`` file -- asked for a name the first time."""
        from navigator.widgets.shell.edit_line_dialog import EditLineDialog

        app = self.application
        request = self.current_request()
        path = self.path
        if path is None:
            if app is None:
                return False
            folder = self.root or await asyncio.to_thread(data_folder, "requests")
            box = EditLineDialog(str(folder / "request.bru"), history="plugin_api_request")
            box.title = tr("Save request as")
            chosen = await box.execute(app)
            if not chosen:
                return False
            path = Path(chosen).expanduser()
            if path.suffix != ".bru":
                path = path.with_suffix(".bru")
        self.file = to_bru(request, self.file)
        if not await self._write(path, self.file.dumps().encode("utf-8"), "api request"):
            return False
        self.path = path
        self.root = await asyncio.to_thread(collection.root_of, path)
        self._request = request
        self._saved = self.current_request()
        self._follow_title()
        return True

    async def _write(self, path: Path, data: bytes, origin: str) -> bool:
        """*data* written to *path* -- the ``file.write`` hook asked and told -- the panels told."""
        from navigator.lib.plugins import hooks
        from navigator.widgets.editor.edit_window.edit_window import FileSaved

        call = await hooks.ask_write(path, origin)
        if call.vetoed:
            self.status.text = call.reason or tr("Refused")
            return False
        existed = path.exists()
        try:
            await asyncio.to_thread(path.write_bytes, data)
        except OSError as error:
            self.status.text = tr("Cannot write {path}: {error}").format(path=path, error=error.strerror or error)
            return False
        hooks.told_written(path, origin, existed)
        self.status.text = tr("Saved {path}").format(path=path)
        if self.parent is not None:
            await self.emit(FileSaved(path))
        return True


__all__ = ["CHOSEN", "NO_ENVIRONMENT", "RequestWindow"]
