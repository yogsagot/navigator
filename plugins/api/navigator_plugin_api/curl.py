"""A ``curl`` command line read as a request, and a request written as one.

Read: split as a POSIX shell splits words (``shlex``), line continuations
(``\\`` at a line's end) joined first.  What is understood:

- the URL (the first word that is not an option, or ``--url``);
- ``-X``/``--request`` the method; ``-I``/``--head`` HEAD; ``-G``/``--get`` puts
  the data in the query instead;
- ``-H``/``--header``; ``-A``/``--user-agent``; ``-e``/``--referer``;
  ``-b``/``--cookie``;
- ``-u``/``--user`` as Basic auth;
- ``-d``/``--data``/``--data-raw``/``--data-binary``/``--data-ascii`` and
  ``--data-urlencode``: the body (a JSON-looking one, or one sent with a JSON
  content type, a ``json`` body; ``name=value&...`` a form); ``--json`` a JSON
  body with its two headers;
- ``-F``/``--form``: a multipart form (``@file`` kept as ``@file(path)``).

Anything else (``-s``, ``-L``, ``-k``, ``--compressed``...) is passed over.
Written: ``curl`` with the method when it is not GET, the headers, the auth
and the body, each quoted for a POSIX shell, one option a line.
"""

from __future__ import annotations

import json
import shlex
from urllib.parse import parse_qsl, urlsplit, urlunsplit

from navigator_plugin_api.bru import Entry
from navigator_plugin_api.request import TEXT_BODIES, Request


class CurlError(ValueError):
    """A command line that is not a usable ``curl`` command."""


_DATA = ("-d", "--data", "--data-raw", "--data-binary", "--data-ascii")
#: Options that take a value this does not use, so their value is not taken for the URL.
_SKIPPED_WITH_VALUE = {"-o", "--output", "-m", "--max-time", "--connect-timeout", "-w", "--write-out", "-x",
                       "--proxy", "--cacert", "--cert", "--key", "-c", "--cookie-jar", "--retry", "-r", "--range",
                       "-T", "--upload-file", "--resolve", "--limit-rate"}


def parse(command: str) -> Request:
    """The request *command* makes; :class:`CurlError` when it is not one."""
    text = command.replace("\\\r\n", " ").replace("\\\n", " ")
    try:
        words = shlex.split(text)
    except ValueError as error:
        raise CurlError(str(error)) from None
    if not words or words[0] not in ("curl", "curl.exe"):
        raise CurlError("not a curl command")
    request = Request(name="Imported request")
    method = ""
    url = ""
    data: list[str] = []
    form: list[Entry] = []
    get = False
    json_body = False
    words = words[1:]
    index = 0

    def value() -> str:
        nonlocal index
        index += 1
        if index >= len(words):
            raise CurlError(f"{words[index - 1]} needs a value")
        return words[index]

    while index < len(words):
        word = words[index]
        if word.startswith("--") and "=" in word and word.split("=", 1)[0] in (
                "--request", "--header", "--data", "--data-raw", "--url", "--user", "--json"):
            words[index:index + 1] = word.split("=", 1)
            word = words[index]
        if word in ("-X", "--request"):
            method = value().lower()
        elif word in ("-H", "--header"):
            key, _, val = value().partition(":")
            request.headers.append(Entry(key.strip(), val.strip()))
        elif word in ("-A", "--user-agent"):
            request.headers.append(Entry("User-Agent", value()))
        elif word in ("-e", "--referer"):
            request.headers.append(Entry("Referer", value()))
        elif word in ("-b", "--cookie"):
            request.headers.append(Entry("Cookie", value()))
        elif word in ("-u", "--user"):
            user, _, password = value().partition(":")
            request.auth_mode = "basic"
            request.auth["basic"] = {"username": user, "password": password}
        elif word in _DATA:
            data.append(value())
        elif word == "--data-urlencode":
            data.append(value())
        elif word == "--json":
            data.append(value())
            json_body = True
        elif word in ("-F", "--form"):
            key, _, val = value().partition("=")
            form.append(Entry(key, f"@file({val[1:]})" if val.startswith("@") else val))
        elif word in ("-G", "--get"):
            get = True
        elif word in ("-I", "--head"):
            method = "head"
        elif word == "--url":
            url = value()
        elif word in _SKIPPED_WITH_VALUE:
            index += 1
        elif word.startswith("-"):
            pass
        elif not url:
            url = word
        index += 1
    if not url:
        raise CurlError("the command names no URL")
    if json_body:
        _ensure(request, "Content-Type", "application/json")
        _ensure(request, "Accept", "application/json")
    joined = "&".join(data)
    if get and data:
        split = urlsplit(url)
        url = urlunsplit(split._replace(query="&".join(part for part in (split.query, joined) if part)))
        data = []
    request.url, request.query = _split_query(url)
    if form:
        request.body_kind = "multipart-form"
        request.body_entries["multipart-form"] = form
        method = method or "post"
    elif data:
        content_type = next((h.value for h in request.headers if h.key.lower() == "content-type"), "")
        if json_body or "json" in content_type or _looks_json(joined):
            request.body_kind = "json"
            request.body_text["json"] = _pretty(joined)
        elif "xml" in content_type:
            request.body_kind = "xml"
            request.body_text["xml"] = joined
        elif "=" in joined and not content_type.startswith("text/"):
            request.body_kind = "form-urlencoded"
            request.body_entries["form-urlencoded"] = [Entry(k, v) for k, v in parse_qsl(joined, keep_blank_values=True)]
        else:
            request.body_kind = "text"
            request.body_text["text"] = joined
        method = method or "post"
    request.method = method or "get"
    return request


def _ensure(request: Request, key: str, value: str) -> None:
    if not any(header.key.lower() == key.lower() for header in request.headers):
        request.headers.append(Entry(key, value))


def _looks_json(text: str) -> bool:
    text = text.strip()
    if not text or text[0] not in "[{":
        return False
    try:
        json.loads(text)
    except ValueError:
        return False
    return True


def _pretty(text: str) -> str:
    try:
        return json.dumps(json.loads(text), indent=2, ensure_ascii=False)
    except ValueError:
        return text


def _split_query(url: str) -> tuple[str, list[Entry]]:
    """*url* as it is -- Bruno's URL line keeps its query -- and the query as
    entries, the ``params:query`` block that mirrors it.  A ``{{var}}`` stays
    as written."""
    _base, sep, query = url.partition("?")
    if not sep:
        return url, []
    return url, [Entry(k, v) for k, v in parse_qsl(query, keep_blank_values=True)]


def quote(word: str) -> str:
    """*word* quoted for a POSIX shell."""
    return shlex.quote(word)


def export(request: Request, *, url: str | None = None, headers: list[tuple[str, str]] | None = None,
           body: str | bytes | None = None) -> str:
    """*request* as a ``curl`` command, one option a line.  *url*, *headers* and
    *body*, when given, are what was resolved for sending (variables filled in,
    auth and inherited headers added); else the request's own, as written."""
    lines = ["curl"]
    if request.method != "get":
        lines.append(f"-X {request.method.upper()}")
    lines.append(quote(url if url is not None else request.url))
    pairs = headers if headers is not None else [(h.key, h.value) for h in request.headers if h.enabled]
    for key, value in pairs:
        lines.append(f"-H {quote(f'{key}: {value}')}")
    if headers is None and request.auth_mode == "basic":
        fields = request.auth.get("basic", {})
        lines.append(f"-u {quote(fields.get('username', '') + ':' + fields.get('password', ''))}")
    if body is not None:
        text = body.decode("utf-8", "replace") if isinstance(body, bytes) else body
        if text:
            lines.append(f"--data-raw {quote(text)}")
    elif request.body_kind in TEXT_BODIES:
        text = request.body_text.get(request.body_kind, "")
        if text:
            lines.append(f"--data-raw {quote(text)}")
    elif request.body_kind == "form-urlencoded":
        for entry in request.body_entries.get("form-urlencoded", []):
            if entry.enabled:
                lines.append(f"--data-urlencode {quote(f'{entry.key}={entry.value}')}")
    elif request.body_kind == "multipart-form":
        for entry in request.body_entries.get("multipart-form", []):
            if entry.enabled:
                value = entry.value
                if value.startswith("@file(") and value.endswith(")"):
                    value = "@" + value[6:-1]
                lines.append(f"-F {quote(f'{entry.key}={value}')}")
    return " \\\n  ".join(lines)


__all__ = ["CurlError", "export", "parse", "quote"]
