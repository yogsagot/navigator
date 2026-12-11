"""One request, as the API client edits and sends it, read from and written into its ``.bru`` file.

:class:`Request` is what a request window shows: the method and URL, the query
and path parameters, headers, the body (its kind and, for each kind, what it
holds), the auth (its mode and each mode's fields), its own variables and its
docs.  :func:`from_bru` reads it from a :class:`~navigator_plugin_api.bru.BruFile`;
:func:`to_bru` writes it back into the same file object, so what the request
does not hold -- scripts, tests, asserts, blocks Bruno added since -- stays as it
was read.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from navigator_plugin_api.bru import BruFile, Entry

#: The methods, as Bruno names their blocks (lower case) and a request line spells them.
METHODS = ("get", "post", "put", "patch", "delete", "head", "options", "trace", "connect")
#: Body kinds: ``none`` and the ``body:*`` blocks the client edits.
BODY_KINDS = ("none", "json", "text", "xml", "form-urlencoded", "multipart-form")
#: Body kinds that are text; the others are ``key: value`` entries.
TEXT_BODIES = ("json", "text", "xml")
#: Auth modes: ``none``, ``inherit`` (the folder's or collection's), and the ``auth:*`` blocks.
AUTH_MODES = ("none", "inherit", "basic", "bearer", "apikey", "oauth2")
#: Each auth mode's fields, in the order its block writes them.
AUTH_FIELDS = {
    "basic": ("username", "password"),
    "bearer": ("token",),
    "apikey": ("key", "value", "placement"),
    "oauth2": ("grant_type", "access_token_url", "client_id", "client_secret", "scope"),
}


@dataclass
class Request:
    """A request's parts (see the module's documentation)."""

    name: str = ""
    seq: int = 1
    method: str = "get"
    url: str = ""
    query: list[Entry] = field(default_factory=list)
    path_params: list[Entry] = field(default_factory=list)
    headers: list[Entry] = field(default_factory=list)
    body_kind: str = "none"
    #: The text of each text body kind written so far (switching kind keeps the others).
    body_text: dict[str, str] = field(default_factory=dict)
    #: The entries of each entry body kind.
    body_entries: dict[str, list[Entry]] = field(default_factory=dict)
    auth_mode: str = "none"
    #: Each auth mode's fields, as written.
    auth: dict[str, dict[str, str]] = field(default_factory=dict)
    vars: list[Entry] = field(default_factory=list)
    docs: str = ""

    @property
    def body(self) -> str | list[Entry] | None:
        """What the current body kind holds: text, entries, or None for ``none``."""
        if self.body_kind in TEXT_BODIES:
            return self.body_text.get(self.body_kind, "")
        if self.body_kind == "none":
            return None
        return self.body_entries.get(self.body_kind, [])

    def auth_value(self, key: str) -> str:
        """Field *key* of the current auth mode, "" when not set."""
        return self.auth.get(self.auth_mode, {}).get(key, "")


def from_bru(file: BruFile, *, name: str = "") -> Request:
    """The request *file* holds (*name*: the file's stem, for a file with no ``meta`` name)."""
    method = next((block.name for block in file.blocks if block.name in METHODS), "get")
    seq_text = file.value("meta", "seq", "1")
    request = Request(
        name=file.value("meta", "name", name) or name,
        seq=int(seq_text) if seq_text.isdigit() else 1,
        method=method,
        url=file.value(method, "url"),
        query=file.dict("params:query"),
        path_params=file.dict("params:path"),
        headers=file.dict("headers"),
        body_kind=file.value(method, "body", "none") or "none",
        auth_mode=file.value(method, "auth", "none") or "none",
        vars=file.dict("vars:pre-request"),
        docs=file.text("docs"),
    )
    for kind in BODY_KINDS[1:]:
        block = f"body:{kind}"
        if file.get(block) is None:
            continue
        if kind in TEXT_BODIES:
            request.body_text[kind] = file.text(block)
        else:
            request.body_entries[kind] = file.dict(block)
    for mode, keys in AUTH_FIELDS.items():
        if file.get(f"auth:{mode}") is not None:
            request.auth[mode] = {entry.key: entry.value for entry in file.dict(f"auth:{mode}")}
    return request


def to_bru(request: Request, file: BruFile | None = None) -> BruFile:
    """*request* written into *file* -- a new one when None -- block by block,
    every block it does not hold kept as read."""
    file = file if file is not None else BruFile(tail="\n")
    meta = [Entry(entry.key, entry.value, entry.enabled) for entry in file.dict("meta")] or [Entry("type", "http")]
    _put(meta, "name", request.name, first=True)
    _put(meta, "type", "http")
    _put(meta, "seq", str(request.seq))
    file.set("meta", meta)
    for method in METHODS:
        if method != request.method and file.get(method) is not None:
            file.set(method, None)
    line = [Entry(entry.key, entry.value, entry.enabled) for entry in file.dict(request.method)]
    _put(line, "url", request.url)
    _put(line, "body", request.body_kind)
    _put(line, "auth", request.auth_mode)
    file.set(request.method, line, after="meta")
    previous = request.method
    for name, entries in (("params:query", request.query), ("params:path", request.path_params),
                          ("headers", request.headers)):
        file.set(name, list(entries) if entries else None, after=previous)
        if entries:
            previous = name
    for mode, keys in AUTH_FIELDS.items():
        fields = request.auth.get(mode)
        if fields is None:
            continue
        ordered = [Entry(key, fields.get(key, "")) for key in keys] + [
            Entry(key, value) for key, value in fields.items() if key not in keys]
        file.set(f"auth:{mode}", ordered, after=previous)
        previous = f"auth:{mode}"
    for kind in BODY_KINDS[1:]:
        # A kind only looked at in passing -- nothing in it, no block of it in
        # the file -- leaves no empty block behind.
        block = f"body:{kind}"
        if kind in TEXT_BODIES and kind in request.body_text:
            if request.body_text[kind] or file.get(block) is not None:
                file.set(block, request.body_text[kind], after=previous)
                previous = block
        elif kind in request.body_entries:
            if request.body_entries[kind] or file.get(block) is not None:
                file.set(block, list(request.body_entries[kind]), after=previous)
                previous = block
    file.set("vars:pre-request", list(request.vars) if request.vars else None, after=previous)
    file.set("docs", request.docs if request.docs else None)
    return file


def _put(entries: list[Entry], key: str, value: str, *, first: bool = False) -> None:
    for entry in entries:
        if entry.key == key:
            entry.value, entry.enabled = value, True
            return
    if first:
        entries.insert(0, Entry(key, value))
    else:
        entries.append(Entry(key, value))


def new_file(request: Request) -> str:
    """A new ``.bru`` text for *request*."""
    return to_bru(request).dumps()


__all__ = ["AUTH_FIELDS", "AUTH_MODES", "BODY_KINDS", "METHODS", "Request", "TEXT_BODIES", "from_bru", "new_file",
           "to_bru"]
