"""A Postman collection (v2.1, and v2.0, which reads the same here) as a :class:`~.write.Tree`.

Postman's ``item`` tree is the collection's: an item with ``item`` of its own
is a folder, one with ``request`` a request.  What is carried:

- the method, the URL (``raw``, or put together from ``host``, ``path`` and
  ``query``), the query (a parameter Postman keeps off, ``~``), the path
  variables (``:id``), the headers;
- the body: ``raw`` (JSON when its language or content type says so, else
  XML or text), ``urlencoded``, ``formdata`` (a file field as ``@file(...)``);
  ``graphql`` as a JSON body Bruno's way of sending it would read;
- the auth: ``basic``, ``bearer``, ``apikey``, ``oauth2`` (client credentials)
  -- a request with none inherits, as in Postman, ``noauth`` is none --, and
  the collection's and each folder's own;
- descriptions as docs, collection variables as the collection's own.

``{{variables}}`` are written the same way in both, so they are kept as they are.
Scripts (``event``) are left behind: this plugin runs none.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from navigator_plugin_api.bru import Entry
from navigator_plugin_api.importers.write import Folder, Tree
from navigator_plugin_api.request import METHODS, Request


class PostmanError(ValueError):
    """A file that is not a Postman collection."""


def load(path: Path) -> Tree:
    """The collection in *path*; :class:`PostmanError` when it is not one.  On a thread."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise PostmanError(f"{path.name}: {error}") from None
    return parse(data)


def parse(data: Any) -> Tree:
    """A Postman collection's JSON as a :class:`Tree`."""
    if not isinstance(data, dict) or "item" not in data or not isinstance(data.get("info"), dict):
        raise PostmanError("not a Postman collection: no info and item")
    info = data["info"]
    root = Folder(str(info.get("name") or "Postman collection"), docs=_text(info.get("description")))
    _auth_into(root, data.get("auth"))
    root.items = [_item(item) for item in data.get("item") or [] if isinstance(item, dict)]
    variables = [Entry(str(v.get("key", "")), _value(v.get("value")), not v.get("disabled"))
                 for v in data.get("variable") or [] if isinstance(v, dict) and v.get("key")]
    return Tree(root, variables)


def _item(item: dict[str, Any]) -> Folder | Request:
    name = str(item.get("name") or "untitled")
    if isinstance(item.get("item"), list):
        folder = Folder(name, docs=_text(item.get("description")))
        _auth_into(folder, item.get("auth"))
        folder.items = [_item(child) for child in item["item"] if isinstance(child, dict)]
        return folder
    request = item.get("request")
    if isinstance(request, str):  # a bare URL
        request = {"method": "GET", "url": request}
    if not isinstance(request, dict):
        request = {}
    made = Request(name=name, docs=_text(request.get("description") or item.get("description")))
    method = str(request.get("method") or "GET").lower()
    made.method = method if method in METHODS else "get"
    made.url, made.query, made.path_params = _url(request.get("url"))
    made.headers = [Entry(str(h.get("key", "")), _value(h.get("value")), not h.get("disabled"))
                    for h in request.get("header") or [] if isinstance(h, dict) and h.get("key")]
    _body_into(made, request.get("body"))
    auth = request.get("auth")
    if auth is None:
        made.auth_mode = "inherit"
    else:
        mode, fields = _auth(auth)
        made.auth_mode = mode
        if fields:
            made.auth[mode] = fields
    return made


def _url(url: Any) -> tuple[str, list[Entry], list[Entry]]:
    """``(url, query, path variables)`` from Postman's URL -- a string or its parts."""
    if isinstance(url, str):
        return url, _query_of(url), []
    if not isinstance(url, dict):
        return "", [], []
    query = [Entry(str(q.get("key", "")), _value(q.get("value")), not q.get("disabled"))
             for q in url.get("query") or [] if isinstance(q, dict) and q.get("key") is not None]
    path_vars = [Entry(str(v.get("key", "")), _value(v.get("value")))
                 for v in url.get("variable") or [] if isinstance(v, dict) and v.get("key")]
    raw = url.get("raw")
    if not isinstance(raw, str) or not raw:
        host = url.get("host")
        host = ".".join(host) if isinstance(host, list) else str(host or "")
        path = url.get("path")
        path = "/".join(str(p) for p in path) if isinstance(path, list) else str(path or "")
        protocol = f"{url['protocol']}://" if url.get("protocol") else ""
        raw = f"{protocol}{host}/{path}".rstrip("/") if path else f"{protocol}{host}"
        sent = [f"{q.key}={q.value}" for q in query if q.enabled]
        if sent:
            raw += "?" + "&".join(sent)
    return raw, query, path_vars


def _query_of(url: str) -> list[Entry]:
    from urllib.parse import parse_qsl

    _base, sep, query = url.partition("?")
    return [Entry(k, v) for k, v in parse_qsl(query, keep_blank_values=True)] if sep else []


def _body_into(request: Request, body: Any) -> None:
    if not isinstance(body, dict) or body.get("disabled"):
        return
    mode = body.get("mode")
    if mode == "raw":
        text = str(body.get("raw") or "")
        language = str(((body.get("options") or {}).get("raw") or {}).get("language") or "")
        content_type = next((h.value for h in request.headers if h.key.lower() == "content-type"), "")
        if language == "json" or "json" in content_type or text.lstrip()[:1] in ("{", "["):
            kind = "json"
        elif language == "xml" or "xml" in content_type:
            kind = "xml"
        else:
            kind = "text"
        request.body_kind = kind
        request.body_text[kind] = text
    elif mode == "urlencoded":
        request.body_kind = "form-urlencoded"
        request.body_entries["form-urlencoded"] = [
            Entry(str(p.get("key", "")), _value(p.get("value")), not p.get("disabled"))
            for p in body.get("urlencoded") or [] if isinstance(p, dict) and p.get("key")]
    elif mode == "formdata":
        entries = []
        for part in body.get("formdata") or []:
            if not isinstance(part, dict) or not part.get("key"):
                continue
            if part.get("type") == "file":
                source = part.get("src")
                source = source[0] if isinstance(source, list) and source else source
                value = f"@file({source})" if source else "@file()"
            else:
                value = _value(part.get("value"))
            entries.append(Entry(str(part["key"]), value, not part.get("disabled")))
        request.body_kind = "multipart-form"
        request.body_entries["multipart-form"] = entries
    elif mode == "graphql":
        graphql = body.get("graphql") or {}
        variables = graphql.get("variables")
        if isinstance(variables, str):
            try:
                variables = json.loads(variables) if variables.strip() else {}
            except ValueError:
                variables = {}
        request.body_kind = "json"
        request.body_text["json"] = json.dumps({"query": graphql.get("query", ""), "variables": variables or {}},
                                               indent=2, ensure_ascii=False)


def _auth(auth: Any) -> tuple[str, dict[str, str]]:
    """Postman's auth as Bruno's mode and fields."""
    if not isinstance(auth, dict):
        return "none", {}
    kind = auth.get("type")
    values = {str(p.get("key")): _value(p.get("value")) for p in auth.get(kind) or [] if isinstance(p, dict)} \
        if isinstance(auth.get(kind), list) else {}
    if kind == "basic":
        return "basic", {"username": values.get("username", ""), "password": values.get("password", "")}
    if kind == "bearer":
        return "bearer", {"token": values.get("token", "")}
    if kind == "apikey":
        return "apikey", {"key": values.get("key", ""), "value": values.get("value", ""),
                          "placement": "queryparams" if values.get("in") == "query" else "header"}
    if kind == "oauth2":
        return "oauth2", {"grant_type": "client_credentials", "access_token_url": values.get("accessTokenUrl", ""),
                          "client_id": values.get("clientId", ""), "client_secret": values.get("clientSecret", ""),
                          "scope": values.get("scope", "")}
    return "none", {}


def _auth_into(folder: Folder, auth: Any) -> None:
    if auth is None:
        return
    folder.auth_mode, folder.auth = _auth(auth)


def _value(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)
    return str(value)


def _text(value: Any) -> str:
    """A description: Postman's is text, or ``{content: ...}``."""
    if isinstance(value, dict):
        value = value.get("content")
    return str(value).strip() if value else ""


__all__ = ["PostmanError", "load", "parse"]
