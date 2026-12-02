"""One language server: its process, and JSON-RPC over its standard input and output.

Everything here runs on the application's loop -- the pipes are asyncio's,
so nothing waits on them -- and nothing here is reactive: what a server says
about a text goes to that text's :class:`~navigator.lib.editor.lsp.sync.TextSync`,
which tells the editors showing it.

A server is started once for a command and a project root
(:mod:`navigator.lib.editor.lsp.servers`) and initialised before anything
else is sent: what is sent meanwhile waits in :attr:`LanguageClient._outbox`.
The text is sent whole on every change (``TextDocumentSyncKind.Full``), which
every server takes; the version number says which text a report was made on.
"""

from __future__ import annotations

import asyncio
import contextlib
import os
from pathlib import Path
from typing import TYPE_CHECKING, Any, Awaitable, Callable

from navigator.lib.editor.lsp import protocol
from navigator.lib.editor.lsp.config import ServerSpec

if TYPE_CHECKING:
    from navigator.lib.editor.lsp.sync import TextSync

#: How long ``shutdown`` and the process's exit are waited for when stopping.
STOP_TIMEOUT = 2.0
#: How long ``initialize`` may take before the server is given up on.
START_TIMEOUT = 60.0

#: JSON-RPC's *method not found*, for a request this client does not know.
METHOD_NOT_FOUND = -32601


class ServerError(Exception):
    """A request the server answered with an error, or could not answer."""


class LanguageClient:
    """A server for one command and one project root."""

    def __init__(self, spec: ServerSpec, root: Path) -> None:
        self.spec = spec
        self.root = root
        #: ``new``, ``starting``, ``ready``, ``failed`` or ``stopped``.
        self.state = "new"
        #: Why the server could not be started, or stopped on its own.
        self.failure = ""
        #: What a character counts on this server (``protocol.ENCODINGS``).
        self.encoding = "utf-16"
        #: The server's ``capabilities``, once initialised.
        self.capabilities: dict[str, Any] = {}
        #: The texts open on it, by URI.
        self.documents: dict[str, TextSync] = {}
        #: Called with no arguments when it stops: idle, failed, or gone.
        self.on_stopped: list[Callable[[], None]] = []
        #: Makes a ``WorkspaceEdit`` the server asks for (``workspace/applyEdit``,
        #: which a code action's command sends) and says whether it was made;
        #: None refuses every one.  Set by the editor.
        self.apply_edit: Callable[[Any], Awaitable[bool]] | None = None
        self._process: asyncio.subprocess.Process | None = None
        self._reader_task: asyncio.Task[None] | None = None
        self._started: asyncio.Future[bool] | None = None
        self._pending: dict[int, asyncio.Future[Any]] = {}
        self._next_id = 0
        self._outbox: list[bytes] = []

    # -- starting and stopping -------------------------------------------------------

    def start(self) -> None:
        """Start the server in the background; :meth:`wait_started` says how it went."""
        if self.state != "new":
            return
        self.state = "starting"
        loop = asyncio.get_running_loop()
        self._started = loop.create_future()
        self._reader_task = loop.create_task(self._run())

    async def wait_started(self) -> bool:
        """True once the server is initialised, False if it failed to start."""
        if self.state == "ready":
            return True
        if self._started is None:
            return False
        return await asyncio.shield(self._started)

    async def _run(self) -> None:
        try:
            self._process = await asyncio.create_subprocess_exec(
                *self.spec.command, cwd=str(self.root),
                stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.DEVNULL, start_new_session=True,
            )
        except OSError as error:
            self._fail(error.strerror or str(error))
            return
        loop = asyncio.get_running_loop()
        reading = loop.create_task(self._read())
        try:
            result = await asyncio.wait_for(self._request("initialize", self._initialize_params()),
                                            START_TIMEOUT)
        except (ServerError, asyncio.TimeoutError, ConnectionError) as error:
            self._fail(str(error) or "no answer to initialize")
            await self._kill()
            reading.cancel()
            return
        self.capabilities = (result.get("capabilities") or {}) if isinstance(result, dict) else {}
        encoding = self.capabilities.get("positionEncoding", "utf-16")
        self.encoding = encoding if encoding in protocol.ENCODINGS else "utf-16"
        self.state = "ready"
        self._write(protocol.encode({"jsonrpc": "2.0", "method": "initialized", "params": {}}))
        for data in self._outbox:
            self._write(data)
        self._outbox.clear()
        if self._started is not None and not self._started.done():
            self._started.set_result(True)
        with contextlib.suppress(asyncio.CancelledError):
            await reading
        if self.state == "ready":
            self._fail("the server stopped")

    def _initialize_params(self) -> dict[str, Any]:
        from navigator import __version__

        root = self.root
        return {
            "processId": os.getpid(),
            "clientInfo": {"name": "Navigator", "version": __version__},
            "rootUri": protocol.uri_of(root),
            "rootPath": str(root),
            "workspaceFolders": [{"uri": protocol.uri_of(root), "name": root.name or str(root)}],
            "capabilities": {
                "general": {"positionEncodings": list(protocol.ENCODINGS)},
                "textDocument": {
                    "synchronization": {"dynamicRegistration": False, "didSave": True},
                    "publishDiagnostics": {"relatedInformation": False, "versionSupport": True},
                    "hover": {"dynamicRegistration": False, "contentFormat": ["plaintext", "markdown"]},
                    "definition": {"dynamicRegistration": False, "linkSupport": True},
                    "references": {"dynamicRegistration": False},
                    "completion": {"dynamicRegistration": False, "completionItem": {
                        "snippetSupport": False,
                        "resolveSupport": {"properties": ["additionalTextEdits", "detail", "documentation"]}}},
                    "formatting": {"dynamicRegistration": False},
                    "rangeFormatting": {"dynamicRegistration": False},
                    "rename": {"dynamicRegistration": False, "prepareSupport": True},
                    "codeAction": {
                        "dynamicRegistration": False, "isPreferredSupport": True, "disabledSupport": True,
                        "dataSupport": True, "resolveSupport": {"properties": ["edit"]},
                        "codeActionLiteralSupport": {"codeActionKind": {"valueSet": [
                            "", "quickfix", "refactor", "refactor.extract", "refactor.inline",
                            "refactor.rewrite", "source", "source.organizeImports"]}}},
                    "signatureHelp": {"dynamicRegistration": False, "signatureInformation": {
                        "parameterInformation": {"labelOffsetSupport": True},
                        "activeParameterSupport": True}},
                },
                "workspace": {"workspaceFolders": True, "configuration": True, "applyEdit": True,
                              "workspaceEdit": {"documentChanges": True}},
                "window": {"workDoneProgress": False},
            },
        }

    def _fail(self, why: str) -> None:
        self.failure = why
        self.state = "failed" if self.state in ("new", "starting") else "stopped"
        if self._started is not None and not self._started.done():
            self._started.set_result(False)
        for future in self._pending.values():
            if not future.done():
                future.set_exception(ServerError(why))
        self._pending.clear()
        self._outbox.clear()
        for listener in list(self.on_stopped):
            listener()

    async def stop(self) -> None:
        """``shutdown`` and ``exit``, waited for a little, then the process killed."""
        state, self.state = self.state, "stopped"
        if state == "ready" and self._process is not None:
            with contextlib.suppress(ServerError, asyncio.TimeoutError, ConnectionError):
                await asyncio.wait_for(self._request("shutdown", None), STOP_TIMEOUT)
            self._write(protocol.encode({"jsonrpc": "2.0", "method": "exit"}))
        await self._kill()
        if self._reader_task is not None:
            self._reader_task.cancel()
            with contextlib.suppress(asyncio.CancelledError, Exception):
                await self._reader_task
        self._fail("stopped")

    async def _kill(self) -> None:
        process = self._process
        if process is None or process.returncode is not None:
            return
        if process.stdin is not None:
            with contextlib.suppress(Exception):
                process.stdin.close()
        try:
            await asyncio.wait_for(process.wait(), STOP_TIMEOUT)
        except asyncio.TimeoutError:
            with contextlib.suppress(ProcessLookupError):
                process.kill()
            with contextlib.suppress(Exception):
                await process.wait()

    # -- sending ---------------------------------------------------------------------

    def _write(self, data: bytes) -> None:
        process = self._process
        if process is None or process.stdin is None or process.stdin.is_closing():
            return
        with contextlib.suppress(ConnectionError, RuntimeError):
            process.stdin.write(data)

    def notify(self, method: str, params: Any) -> None:
        """Send a notification -- held back until the server is initialised."""
        data = protocol.encode({"jsonrpc": "2.0", "method": method, "params": params})
        if self.state == "ready":
            self._write(data)
        elif self.state in ("new", "starting"):
            self._outbox.append(data)

    async def request(self, method: str, params: Any) -> Any:
        """Ask the server, once it is initialised; ``ServerError`` if it cannot answer."""
        if not await self.wait_started():
            raise ServerError(self.failure)
        return await self._request(method, params)

    def _request(self, method: str, params: Any) -> asyncio.Future[Any]:
        self._next_id += 1
        future: asyncio.Future[Any] = asyncio.get_running_loop().create_future()
        self._pending[self._next_id] = future
        message: dict[str, Any] = {"jsonrpc": "2.0", "id": self._next_id, "method": method}
        if params is not None:
            message["params"] = params
        self._write(protocol.encode(message))
        return future

    # -- receiving -------------------------------------------------------------------

    async def _read(self) -> None:
        process = self._process
        assert process is not None and process.stdout is not None
        reader = protocol.Reader()
        while True:
            data = await process.stdout.read(65536)
            if not data:
                break
            for message in reader.feed(data):
                self._dispatch(message)
        for future in self._pending.values():
            if not future.done():
                future.set_exception(ConnectionError("the server stopped"))
        self._pending.clear()

    def _dispatch(self, message: dict[str, Any]) -> None:
        method = message.get("method")
        ident = message.get("id")
        if method is None:
            future = self._pending.pop(ident, None) if isinstance(ident, int) else None
            if future is None or future.done():
                return
            error = message.get("error")
            if error is not None:
                future.set_exception(ServerError(str(error.get("message", error))
                                                 if isinstance(error, dict) else str(error)))
            else:
                future.set_result(message.get("result"))
            return
        params = message.get("params")
        if ident is not None:
            self._answer(ident, method, params)
            return
        if method == "textDocument/publishDiagnostics" and isinstance(params, dict):
            document = self.documents.get(params.get("uri", ""))
            if document is not None:
                document.published(params)

    def _answer(self, ident: Any, method: str, params: Any) -> None:
        """A request from the server: what an editor that offers nothing more says."""
        reply: dict[str, Any] = {"jsonrpc": "2.0", "id": ident}
        if method == "workspace/configuration":
            items = params.get("items", []) if isinstance(params, dict) else []
            reply["result"] = [None] * len(items)
        elif method == "workspace/workspaceFolders":
            reply["result"] = [{"uri": protocol.uri_of(self.root), "name": self.root.name or str(self.root)}]
        elif method == "workspace/applyEdit":
            if self.apply_edit is not None and isinstance(params, dict):
                asyncio.get_running_loop().create_task(self._apply(ident, params.get("edit")))
                return
            reply["result"] = {"applied": False}
        elif method in ("window/workDoneProgress/create", "client/registerCapability",
                        "client/unregisterCapability", "window/showMessageRequest",
                        "window/showDocument"):
            reply["result"] = None
        else:
            reply["error"] = {"code": METHOD_NOT_FOUND, "message": f"{method} is not supported"}
        self._write(protocol.encode(reply))

    async def _apply(self, ident: Any, edit: Any) -> None:
        """``workspace/applyEdit``: made by the editor, then answered."""
        assert self.apply_edit is not None
        try:
            applied = bool(await self.apply_edit(edit))
        except Exception:
            applied = False
        self._write(protocol.encode({"jsonrpc": "2.0", "id": ident, "result": {"applied": applied}}))

    # -- what the server takes ---------------------------------------------------------

    def offers(self, provider: str) -> bool:
        """Whether the server said it answers *provider* (``hoverProvider``,
        ``definitionProvider``...): ``true`` or an options object."""
        value = self.capabilities.get(provider)
        return value is not None and value is not False

    @property
    def change_kind(self) -> int:
        """``TextDocumentSyncKind``: 0 none, else changes are sent (whole)."""
        sync = self.capabilities.get("textDocumentSync", 0)
        if isinstance(sync, dict):
            return int(sync.get("change", 0) or 0)
        return int(sync or 0)

    @property
    def save_kind(self) -> tuple[bool, bool]:
        """Whether ``didSave`` is wanted, and with the text."""
        sync = self.capabilities.get("textDocumentSync", 0)
        if not isinstance(sync, dict):
            # A number alone: open, close and change; save is sent anyway, as
            # servers that want it and say only the number read it.
            return True, False
        save = sync.get("save")
        if isinstance(save, dict):
            return True, bool(save.get("includeText"))
        return bool(save), False
