"""Sending: a request prepared (variables, inherited headers and auth, bodies), sent to a local server, its
answer read, stopped, kept in the history; auth and secrets."""

from __future__ import annotations

import base64
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

import pytest

from navigator_plugin_api import auth, collection, history, secrets, send
from navigator_plugin_api.bru import Entry
from navigator_plugin_api.request import Request

pytest.importorskip("httpx")


class _Handler(BaseHTTPRequestHandler):
    """``/echo`` answers what it was sent as JSON; ``/redirect`` sends to it;
    ``/slow`` waits; ``/big`` sends a megabyte; ``/token`` is an OAuth2
    client-credentials endpoint; ``/status/N`` answers N."""

    def log_message(self, *args) -> None:  # quiet
        pass

    def _answer(self, status: int, body: bytes, content_type: str = "application/json",
                headers: dict[str, str] | None = None) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body)

    def _any(self) -> None:
        split = urlsplit(self.path)
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else b""
        if split.path == "/redirect":
            self.send_response(302)
            self.send_header("Location", "/echo?from=redirect")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        if split.path == "/slow":
            time.sleep(1.5)
        if split.path == "/big":
            self._answer(200, b"x" * (1024 * 1024), "text/plain")
            return
        if split.path.startswith("/status/"):
            self._answer(int(split.path.rsplit("/", 1)[1]), b'{"error": "as asked"}')
            return
        if split.path == "/token":
            form = parse_qs(body.decode())
            if form.get("client_secret") != ["s3cret"]:
                self._answer(401, b'{"error": "invalid_client"}')
                return
            self.server.tokens += 1  # type: ignore[attr-defined]
            self._answer(200, json.dumps({"access_token": f"tok-{self.server.tokens}",  # type: ignore[attr-defined]
                                          "token_type": "Bearer", "expires_in": 3600}).encode())
            return
        self._answer(200, json.dumps({
            "method": self.command, "path": split.path, "query": parse_qs(split.query),
            "headers": {key.lower(): value for key, value in self.headers.items()},
            "body": body.decode("utf-8", "replace"),
        }).encode(), headers={"X-Echo": "yes"})

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = _any

    def do_HEAD(self) -> None:
        self._answer(200, b"")


@pytest.fixture
def server():
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    httpd.tokens = 0  # type: ignore[attr-defined]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{httpd.server_address[1]}"
    httpd.shutdown()
    httpd.server_close()


@pytest.fixture(autouse=True)
def _no_tokens():
    auth.TOKENS.clear()
    yield
    auth.TOKENS.clear()


def sent(prepared, **options):
    return send.Sender(prepared, send.Options(**options)).run()


def echo(response) -> dict:
    return json.loads(response.body)


# -- preparing ----------------------------------------------------------------------------------------------


def test_a_request_in_a_collection_takes_its_folders_and_environment(shop, server):
    request, _file = collection.load(shop / "users" / "list-users.bru")
    local = {e.name: e for e in collection.environments(shop)}["Local"]
    local.vars = [Entry("baseUrl", server), Entry("token", "env-token")]
    local.secret = []
    prepared = send.prepare(request, shop / "users" / "list-users.bru", local, process={})
    assert prepared.url == f"{server}/v1/users?page=1"
    headers = dict(prepared.headers)
    assert headers["Accept"] == "application/json" and headers["X-Client"] == "users-folder"
    assert "X-Debug" not in headers  # disabled
    assert prepared.auth_mode == "bearer" and prepared.auth == {"token": "env-token"}
    got = echo(sent(prepared))
    assert got["headers"]["authorization"] == "Bearer env-token"
    assert got["query"] == {"page": ["1"]}


def test_missing_variables_are_said_and_left_as_written(shop):
    request, _file = collection.load(shop / "users" / "create-user.bru")
    prepared = send.prepare(request, shop / "users" / "create-user.bru", None, process={})
    # ``.env`` is only ``{{process.env.X}}``'s, as in Bruno: with no environment, baseUrl is not set.
    assert prepared.url == "{{baseUrl}}/v1/users"
    assert prepared.missing == ["baseUrl", "adminPassword"]
    assert b'"region": "request"' in prepared.content


def test_path_parameters_and_a_multipart_form(shop, server):
    (shop / "invoices").mkdir()
    (shop / "invoices" / "42.pdf").write_bytes(b"%PDF-1.4 tiny")
    request, _file = collection.load(shop / "orders" / "upload.bru")
    request.url = server + "/orders/:id/invoice"
    prepared = send.prepare(request, shop / "orders" / "upload.bru", None, process={})
    assert prepared.url == f"{server}/orders/42/invoice"
    assert prepared.form == [("note", "paid")] and prepared.files == [("file", shop / "invoices" / "42.pdf")]
    got = echo(sent(prepared))
    assert got["method"] == "PUT" and got["headers"]["content-type"].startswith("multipart/form-data")
    assert "%PDF-1.4 tiny" in got["body"] and 'name="note"' in got["body"] and "draft" not in got["body"]


def test_bodies_get_their_content_type_unless_one_is_written(server):
    json_body = Request(method="post", url=server + "/echo", body_kind="json", body_text={"json": '{"a": 1}'})
    got = echo(sent(send.prepare(json_body, None)))
    assert got["headers"]["content-type"] == "application/json" and got["body"] == '{"a": 1}'
    form = Request(method="post", url=server + "/echo", body_kind="form-urlencoded",
                   body_entries={"form-urlencoded": [Entry("a", "1 2"), Entry("b", "x", enabled=False)]})
    got = echo(sent(send.prepare(form, None)))
    assert got["body"] == "a=1+2" and got["headers"]["content-type"] == "application/x-www-form-urlencoded"
    own = Request(method="post", url=server + "/echo", headers=[Entry("Content-Type", "application/vnd.x+json")],
                  body_kind="text", body_text={"text": "hi"})
    assert echo(sent(send.prepare(own, None)))["headers"]["content-type"] == "application/vnd.x+json"


# -- sending ------------------------------------------------------------------------------------------------


def test_redirects_are_followed_or_not_as_set(server):
    request = Request(url=server + "/redirect")
    followed = sent(send.prepare(request, None))
    assert followed.status == 200 and followed.redirects == 1 and followed.url.endswith("/echo?from=redirect")
    kept = sent(send.prepare(request, None), follow_redirects=False)
    assert kept.status == 302 and kept.header("location") == "/echo?from=redirect"


def test_an_error_status_is_an_answer_not_a_failure(server):
    response = sent(send.prepare(Request(url=server + "/status/404"), None))
    assert (response.status, response.reason, response.content_type) == (404, "Not Found", "application/json")
    assert send.pretty_json(response.body) == '{\n  "error": "as asked"\n}'


def test_a_long_body_is_cut_and_said_so(server):
    response = sent(send.prepare(Request(url=server + "/big"), None), max_body=1000)
    assert response.size == 1000 and response.truncated


def test_a_slow_answer_times_out_and_a_stop_ends_it(server):
    with pytest.raises(send.SendError, match="No answer in 0.3 seconds"):
        sent(send.prepare(Request(url=server + "/slow"), None), timeout=0.3)
    sender = send.Sender(send.prepare(Request(url=server + "/slow"), None))
    threading.Timer(0.2, sender.stop).start()
    started = time.monotonic()
    with pytest.raises(send.SendError):
        sender.run()
    assert sender.stopped and time.monotonic() - started < 1.4


def test_nobody_there_is_said():
    with pytest.raises(send.SendError):
        sent(send.prepare(Request(url="http://127.0.0.1:9/nothing"), None), timeout=2)


def test_a_missing_file_to_upload_is_said(server, tmp_path):
    request = Request(method="post", url=server + "/echo", body_kind="multipart-form",
                      body_entries={"multipart-form": [Entry("f", f"@file({tmp_path}/gone.bin)")]})
    with pytest.raises(send.SendError, match="No such file"):
        sent(send.prepare(request, None))


# -- auth ---------------------------------------------------------------------------------------------------


def test_basic_bearer_and_api_keys_are_applied(server):
    basic = Request(url=server + "/echo", auth_mode="basic", auth={"basic": {"username": "ada", "password": "pw"}})
    got = echo(sent(send.prepare(basic, None)))
    assert got["headers"]["authorization"] == "Basic " + base64.b64encode(b"ada:pw").decode()
    in_query = Request(url=server + "/echo?a=1", auth_mode="apikey",
                       auth={"apikey": {"key": "api_key", "value": "k1", "placement": "queryparams"}})
    assert echo(sent(send.prepare(in_query, None)))["query"] == {"a": ["1"], "api_key": ["k1"]}
    in_header = Request(url=server + "/echo", auth_mode="apikey",
                        auth={"apikey": {"key": "X-Key", "value": "k2", "placement": "header"}})
    assert echo(sent(send.prepare(in_header, None)))["headers"]["x-key"] == "k2"
    written = Request(url=server + "/echo", headers=[Entry("Authorization", "Custom x")], auth_mode="bearer",
                      auth={"bearer": {"token": "t"}})
    assert echo(sent(send.prepare(written, None)))["headers"]["authorization"] == "Custom x"


def test_oauth2_client_credentials_fetches_a_token_once(server):
    fields = {"grant_type": "client_credentials", "access_token_url": server + "/token",
              "client_id": "app", "client_secret": "s3cret", "scope": "read"}
    request = Request(url=server + "/echo", auth_mode="oauth2", auth={"oauth2": fields})
    first = echo(sent(send.prepare(request, None)))
    second = echo(sent(send.prepare(request, None)))
    assert first["headers"]["authorization"] == second["headers"]["authorization"] == "Bearer tok-1"
    bad = Request(url=server + "/echo", auth_mode="oauth2", auth={"oauth2": {**fields, "client_secret": "no"}})
    auth.TOKENS.clear()
    with pytest.raises(send.SendError, match="token endpoint answered 401"):
        sent(send.prepare(bad, None))


def test_secrets_come_from_the_keyring_else_dotenv(shop, monkeypatch):
    kept = {}
    monkeypatch.setattr(secrets, "get", lambda root, env, name: kept.get((env, name)))
    local = {e.name: e for e in collection.environments(shop)}["Local"]
    assert secrets.values(shop, "Local", local.secret, {"adminPassword": "from-dotenv"}) == {
        "adminPassword": "from-dotenv"}
    kept["Local", "token"] = "from-keyring"
    kept["Local", "adminPassword"] = "kept"
    assert secrets.values(shop, "Local", local.secret, {"adminPassword": "from-dotenv"}) == {
        "token": "from-keyring", "adminPassword": "kept"}
    request, _file = collection.load(shop / "users" / "create-user.bru")
    prepared = send.prepare(request, shop / "users" / "create-user.bru", local, process={})
    assert prepared.auth == {"username": "admin", "password": "kept"} and not prepared.missing
    assert secrets.account(shop, "Local", "token") == f"plugin_api:{shop}:Local:token"


# -- history ------------------------------------------------------------------------------------------------


def test_what_is_sent_is_kept_newest_first_and_pruned(server):
    request = Request(name="Echo", method="post", url=server + "/echo", body_kind="text", body_text={"text": "hi"})
    prepared = send.prepare(request, None)
    response = sent(prepared)
    entry = history.record(request, prepared, response, limit=3)
    assert (entry.method, entry.status, entry.name) == ("POST", 200, "Echo")
    back = history.request_of(entry)
    assert back.url == request.url and back.body == "hi"
    again = history.response_of(entry)
    assert again is not None and again.header("x-echo") == "yes" and echo(again)["body"] == "hi"
    history.record(request, prepared, None, error="No answer in 30 seconds", limit=3)
    for _ in range(3):
        history.record(request, prepared, response, limit=3)
    kept = history.entries()
    assert len(kept) == 3 and all(found.status == 200 for found in kept)
    assert history.response_of(history.record(request, prepared, None, error="x", limit=3)) is None
    assert history.clear() == 3
