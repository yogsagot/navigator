"""A request made ready and sent: variables filled in, inherited headers and auth added, the answer read.

Two halves:

- :func:`prepare` -- the request as it goes out (:class:`Prepared`): the URL
  with its ``{{variables}}`` and ``:path`` parameters filled in, the collection's
  and folders' headers under the request's own, the auth (the request's, or
  for ``inherit`` the nearest folder's or the collection's), the body as bytes
  with a content type when the request names none.  Reads the collection's
  files: on a thread.
- :class:`Sender` -- one ``httpx.Client`` call, on a thread, read in chunks so
  :meth:`Sender.stop` (from the loop) ends it; the answer as a
  :class:`Response`, its body cut at ``max_body`` bytes.

httpx is the plugin's own dependency; :func:`available` says when it is missing.
"""

from __future__ import annotations

import json
import mimetypes
import re
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import urlencode, urlsplit

from navigator_plugin_api import auth, collection, secrets, variables
from navigator_plugin_api.request import TEXT_BODIES, Request

#: Each text body's content type, when the request's headers give none.
CONTENT_TYPES = {"json": "application/json", "xml": "application/xml", "text": "text/plain"}
#: How much of a response's body is read at a time.
CHUNK = 64 * 1024
#: The User-Agent sent when the request names none.
USER_AGENT = "Navigator-API-client"


def available() -> str | None:
    """Why requests cannot be sent (httpx is not installed), or None when they can."""
    try:
        import httpx  # noqa: F401
    except ImportError:
        return "httpx is not installed: pip install httpx"
    return None


class SendError(Exception):
    """A request that could not be sent, or whose answer could not be read: said to the user."""


class Stopped(SendError):
    """The request was stopped before its answer was read."""


@dataclass
class Options:
    """How requests are sent: ``[plugin_api]``'s values."""

    timeout: float = 30.0
    follow_redirects: bool = True
    verify_tls: bool = True
    max_body: int = 10 * 1024 * 1024


@dataclass
class Prepared:
    """A request as it goes out."""

    method: str
    url: str
    headers: list[tuple[str, str]] = field(default_factory=list)
    #: The body as bytes, or None for none (multipart: see :attr:`files`).
    content: bytes | None = None
    #: A multipart form: plain fields and files (name, path).
    form: list[tuple[str, str]] = field(default_factory=list)
    files: list[tuple[str, Path]] = field(default_factory=list)
    #: ``basic``, ``bearer``... after inheriting; its fields filled in.
    auth_mode: str = "none"
    auth: dict[str, str] = field(default_factory=dict)
    #: Names nothing set, left as written.
    missing: list[str] = field(default_factory=list)
    #: The collection's root, for keeping a token or the history.
    root: Path | None = None


@dataclass
class Response:
    """What came back."""

    status: int
    reason: str
    http_version: str
    headers: list[tuple[str, str]]
    body: bytes
    #: Whether the body was cut at ``max_body`` bytes.
    truncated: bool
    #: Seconds from sending to the last byte read.
    elapsed: float
    #: The URL that answered, after any redirects.
    url: str
    redirects: int = 0

    @property
    def size(self) -> int:
        """Bytes of body read."""
        return len(self.body)

    def header(self, name: str) -> str:
        """The first header called *name* (case aside), "" when there is none."""
        return next((value for key, value in self.headers if key.lower() == name.lower()), "")

    @property
    def content_type(self) -> str:
        """The media type, its parameters off: ``application/json``."""
        return self.header("content-type").split(";")[0].strip().lower()


def prepare(request: Request, path: Path | None, environment: collection.Environment | None = None,
            *, process: dict[str, str] | None = None) -> Prepared:
    """*request* (read from *path*; None for one not saved, with no collection)
    as it goes out under *environment*.  On a thread: it reads the collection."""
    root = collection.root_of(path) if path is not None else None
    inherited = collection.inherited(path, root) if path is not None and root is not None else collection.Inherited()
    dotenv = collection.dotenv(root) if root is not None else {}
    env_values = environment.values() if environment is not None else {}
    if environment is not None and root is not None and environment.secret:
        env_values.update(secrets.values(root, environment.name, environment.secret, dotenv))
    request_vars = {entry.key: entry.value for entry in request.vars if entry.enabled}
    scope = variables.scope_for(request_vars, inherited.layers, env_values, dotenv,
                                process if process is not None else collection.process_env())
    missing: list[str] = []

    def fill(text: str) -> str:
        done = variables.resolve(text, scope)
        missing.extend(name for name in done.missing if name not in missing)
        return done.text

    url = fill(request.url)
    for entry in request.path_params:
        if entry.enabled:
            # ``:id`` as a whole segment of the path: not a port, not part of another name.
            value = fill(entry.value)
            url = re.sub(rf"(?<=/):{re.escape(entry.key)}(?=[/?#]|$)", lambda _m: value, url)
    headers: dict[str, tuple[str, str]] = {}
    for entry in [*inherited.headers, *(h for h in request.headers if h.enabled)]:
        headers[entry.key.lower()] = (entry.key, fill(entry.value))
    pairs = list(headers.values())
    mode, fields = request.auth_mode, request.auth.get(request.auth_mode, {})
    if mode == "inherit":
        mode, fields = inherited.auth_mode, inherited.auth
    fields = {key: fill(value) for key, value in fields.items()}
    prepared = Prepared(request.method.upper(), url, pairs, auth_mode=mode, auth=fields, missing=missing, root=root)
    _body(request, prepared, fill, root or (path.parent if path is not None else None))
    if not any(key.lower() == "user-agent" for key, _ in prepared.headers):
        prepared.headers.append(("User-Agent", USER_AGENT))
    return prepared


def _body(request: Request, prepared: Prepared, fill: Any, base: Path | None) -> None:
    kind = request.body_kind

    def content_type(value: str) -> None:
        if not any(key.lower() == "content-type" for key, _ in prepared.headers):
            prepared.headers.append(("Content-Type", value))

    if kind in TEXT_BODIES:
        prepared.content = fill(request.body_text.get(kind, "")).encode("utf-8")
        content_type(CONTENT_TYPES[kind])
    elif kind == "form-urlencoded":
        entries = request.body_entries.get(kind, [])
        prepared.content = urlencode([(e.key, fill(e.value)) for e in entries if e.enabled]).encode("ascii")
        content_type("application/x-www-form-urlencoded")
    elif kind == "multipart-form":
        for entry in request.body_entries.get(kind, []):
            if not entry.enabled:
                continue
            value = fill(entry.value)
            if value.startswith("@file(") and value.endswith(")"):
                file = Path(value[6:-1]).expanduser()
                if not file.is_absolute() and base is not None:
                    file = base / file
                prepared.files.append((entry.key, file))
            else:
                prepared.form.append((entry.key, value))


class Sender:
    """One request sent on a thread (:meth:`run`), stoppable from the loop (:meth:`stop`)."""

    def __init__(self, prepared: Prepared, options: Options | None = None) -> None:
        self.prepared = prepared
        self.options = options or Options()
        self._stop = threading.Event()
        self._client: Any = None

    def stop(self) -> None:
        """End the request: at its next chunk, or at once by closing its connection."""
        self._stop.set()
        client = self._client
        if client is not None:
            try:
                client.close()
            except Exception:
                pass

    @property
    def stopped(self) -> bool:
        """Whether :meth:`stop` was asked for."""
        return self._stop.is_set()

    def run(self) -> Response:
        """The request sent and its answer read; :class:`SendError` when it
        could not be, :class:`Stopped` at once when :meth:`stop` is asked for.
        On a thread.

        The exchange itself runs on a worker thread of its own: a request still
        waiting for its answer's headers cannot be interrupted from outside
        (closing httpx's client does not), so a stop leaves it to end by
        itself, its answer dropped, and this returns now."""
        outcome: list[Any] = []
        finished = threading.Event()

        def exchange() -> None:
            try:
                outcome.append(self._exchange())
            except BaseException as error:  # handed to run()
                outcome.append(error)
            finally:
                finished.set()

        threading.Thread(target=exchange, name="nav-api-send", daemon=True).start()
        while not finished.wait(0.05):
            if self._stop.is_set():
                raise Stopped("Stopped")
        result = outcome[0]
        if isinstance(result, BaseException):
            raise result
        return result

    def _exchange(self) -> Response:
        import httpx

        prepared, options = self.prepared, self.options
        timeout = httpx.Timeout(options.timeout)
        handles = []
        try:
            with httpx.Client(timeout=timeout, follow_redirects=options.follow_redirects,
                              verify=options.verify_tls, trust_env=True) as client:
                self._client = client
                if self._stop.is_set():
                    raise Stopped("Stopped")
                headers = list(prepared.headers)
                query: list[tuple[str, str]] = []
                token = None
                if prepared.auth_mode == "oauth2":
                    token = auth.oauth2_token(prepared.auth, client)
                auth.apply(prepared.auth_mode, prepared.auth, headers, query, token=token)
                url = prepared.url
                if query:
                    url += ("&" if urlsplit(url).query else "?") + urlencode(query)
                kwargs: dict[str, Any] = {"headers": headers}
                if prepared.files or prepared.form:
                    files = []
                    for name, path in prepared.files:
                        handle = open(path, "rb")
                        handles.append(handle)
                        files.append((name, (path.name, handle, mimetypes.guess_type(path.name)[0]
                                             or "application/octet-stream")))
                    kwargs["data"] = dict(prepared.form)
                    kwargs["files"] = files
                    kwargs["headers"] = [(k, v) for k, v in headers if k.lower() != "content-type"]
                elif prepared.content is not None:
                    kwargs["content"] = prepared.content
                started = time.monotonic()
                with client.stream(prepared.method, url, **kwargs) as answer:
                    body = bytearray()
                    truncated = False
                    for chunk in answer.iter_bytes(CHUNK):
                        if self._stop.is_set():
                            raise Stopped("Stopped")
                        room = options.max_body - len(body)
                        if len(chunk) > room:
                            body += chunk[:max(0, room)]
                            truncated = True
                            break
                        body += chunk
                    elapsed = time.monotonic() - started
                    return Response(answer.status_code, answer.reason_phrase, answer.http_version,
                                    list(answer.headers.multi_items()), bytes(body), truncated, elapsed,
                                    str(answer.url), len(answer.history))
        except Stopped:
            raise
        except auth.AuthError as error:
            raise SendError(str(error)) from None
        except FileNotFoundError as error:
            raise SendError(f"No such file to send: {error.filename}") from None
        except httpx.TimeoutException:
            if self._stop.is_set():
                raise Stopped("Stopped") from None
            raise SendError(f"No answer in {options.timeout:g} seconds") from None
        except (httpx.HTTPError, OSError, RuntimeError) as error:
            if self._stop.is_set():
                raise Stopped("Stopped") from None
            raise SendError(_said(error)) from None
        finally:
            self._client = None
            for handle in handles:
                handle.close()


def _said(error: BaseException) -> str:
    """An httpx error as a line: its own words, else its kind."""
    text = " ".join(str(error).split())
    return text or type(error).__name__


def pretty_json(body: bytes) -> str | None:
    """*body* as indented JSON, or None when it is not JSON."""
    try:
        return json.dumps(json.loads(body), indent=2, ensure_ascii=False)
    except (ValueError, UnicodeDecodeError):
        return None


__all__ = ["CHUNK", "CONTENT_TYPES", "Options", "Prepared", "Response", "SendError", "Sender", "Stopped",
           "USER_AGENT", "available", "prepare", "pretty_json"]
