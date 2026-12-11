"""The api plugin's model: ``.bru`` read and written back, a request, a collection on the disk, variables, curl."""

from __future__ import annotations

import pytest

from conftest import FIXTURES

from navigator_plugin_api import bru, collection, curl, request as requests
from navigator_plugin_api.bru import BruError, Entry
from navigator_plugin_api.request import Request, from_bru, to_bru
from navigator_plugin_api.variables import names_in, resolve, scope_for

SHOP = FIXTURES / "shop"


# -- the .bru language ------------------------------------------------------------------------------------


@pytest.mark.parametrize("path", sorted(SHOP.rglob("*.bru")), ids=lambda p: str(p.relative_to(SHOP)))
def test_every_fixture_is_written_back_byte_for_byte(path):
    text = path.read_text(encoding="utf-8")
    assert bru.loads(text).dumps() == text


def test_cr_lf_and_odd_spacing_are_kept():
    text = "meta {\r\n  name: x\r\n}\r\n\r\n\r\nget {\r\n  url: http://a\r\n}\r\n"
    assert bru.loads(text).dumps() == text
    spaced = "\n\nmeta {\n  name: x\n}\n   \nget {\n  url: http://a\n}\n\n"
    assert bru.loads(spaced).dumps() == spaced


def test_blocks_are_read_by_kind():
    file = bru.loads((SHOP / "users" / "list-users.bru").read_text())
    assert file.names() == ["meta", "get", "params:query", "headers", "script:post-response", "tests"]
    assert file.dict("params:query") == [Entry("page", "1"), Entry("limit", "50", enabled=False)]
    assert file.dict("params:query", enabled_only=True) == [Entry("page", "1")]
    assert file.text("script:post-response") == 'bru.setVar("firstUser", res.body[0].id);'
    secret = bru.loads((SHOP / "environments" / "Local.bru").read_text()).get("vars:secret")
    assert secret is not None and secret.value == ["token", "adminPassword"]


def test_a_changed_block_is_written_afresh_and_the_rest_as_read():
    text = (SHOP / "users" / "list-users.bru").read_text()
    file = bru.loads(text)
    file.set_entry("headers", "Accept", "text/plain")
    out = file.dumps()
    assert "headers {\n  ~X-Debug: 1\n  Accept: text/plain\n}" in out
    assert out.replace("\n  Accept: text/plain", "") == text
    file.set("docs", "New docs")
    assert file.dumps().endswith("tests {\n  test(\"ok\", function() {\n    expect(res.status).to.equal(200);\n  });\n}"
                                 "\n\ndocs {\n  New docs\n}\n")


def test_what_is_not_bru_is_said_with_its_line():
    with pytest.raises(BruError, match="line 2"):
        bru.loads("meta {\n  no colon here\n}\n")
    with pytest.raises(BruError, match="never closed"):
        bru.loads("meta {\n  name: x\n")
    with pytest.raises(BruError, match="line 1"):
        bru.loads("just text\n")


def test_a_key_with_a_colon_is_quoted():
    text = bru.dumps([("headers", [Entry("a:b", "1"), Entry("plain", "2", enabled=False)])])
    assert text == "headers {\n  'a:b': 1\n  ~plain: 2\n}\n"
    assert bru.loads(text).dict("headers") == [Entry("a:b", "1"), Entry("plain", "2", enabled=False)]


# -- a request -----------------------------------------------------------------------------------------------


def test_a_request_is_read_from_its_blocks():
    file = bru.loads((SHOP / "users" / "create-user.bru").read_text())
    found = from_bru(file)
    assert (found.name, found.seq, found.method) == ("Create user", 2, "post")
    assert found.url == "{{baseUrl}}/{{apiVersion}}/users"
    assert found.body_kind == "json" and '"name": "Ada"' in found.body
    assert found.auth_mode == "basic" and found.auth_value("username") == "admin"
    assert found.vars == [Entry("region", "request")]
    assert found.docs == "Creates a user.\n\nNeeds an admin password."


def test_a_request_written_back_unchanged_is_the_same_text():
    for path in (SHOP / "users" / "create-user.bru", SHOP / "users" / "list-users.bru", SHOP / "orders" / "upload.bru"):
        text = path.read_text()
        file = bru.loads(text)
        assert to_bru(from_bru(file), file).dumps() == text, path.name


def test_a_changed_method_moves_its_block_and_keeps_the_scripts():
    file = bru.loads((SHOP / "users" / "list-users.bru").read_text())
    found = from_bru(file)
    found.method = "post"
    found.body_kind = "json"
    found.body_text["json"] = '{"a": 1}'
    out = to_bru(found, file).dumps()
    assert "\nget {" not in out and "\npost {\n  url: {{baseUrl}}/{{apiVersion}}/users?page=1\n  body: json" in out
    assert 'body:json {\n  {"a": 1}\n}' in out
    assert out.count("script:post-response {") == 1 and "tests {" in out


def test_a_new_request_is_written_as_bruno_writes_one():
    made = Request(name="Ping", seq=3, method="get", url="https://example.com/ping",
                   headers=[Entry("Accept", "*/*")])
    assert requests.new_file(made) == (
        "meta {\n  name: Ping\n  type: http\n  seq: 3\n}\n\n"
        "get {\n  url: https://example.com/ping\n  body: none\n  auth: none\n}\n\n"
        "headers {\n  Accept: */*\n}\n")
    assert from_bru(bru.loads(requests.new_file(made))) == made


# -- a collection ----------------------------------------------------------------------------------------------


def test_the_root_is_found_from_any_file_or_folder_in_it(shop):
    assert collection.root_of(shop / "users" / "list-users.bru") == shop
    assert collection.root_of(shop / "users") == shop
    assert collection.root_of(shop.parent) is None
    assert collection.name_of(shop) == "Shop API"


def test_requests_are_listed_by_seq_with_their_folders(shop):
    items = collection.requests(shop)
    assert [(item.name, item.folder) for item in items] == [("orders", True), ("Users", True)]
    users = items[1].children
    assert [(item.name, item.method) for item in users] == [("List users", "get"), ("Create user", "post")]
    assert collection.next_seq(shop / "users") == 3


def test_a_request_inherits_headers_auth_and_vars_from_its_folders(shop):
    found = collection.inherited(shop / "users" / "list-users.bru")
    assert {entry.key: entry.value for entry in found.headers} == {"Accept": "application/json",
                                                                   "X-Client": "users-folder"}
    assert found.auth_mode == "bearer" and found.auth == {"token": "{{token}}"}
    assert found.layers == [{"apiVersion": "v1", "region": "collection"}, {"region": "folder"}]
    plain = collection.inherited(shop / "orders" / "upload.bru")
    assert plain.layers == [{"apiVersion": "v1", "region": "collection"}, {}]


def test_environments_and_dotenv_are_read_and_written(shop):
    found = {environment.name: environment for environment in collection.environments(shop)}
    assert set(found) == {"Local", "Production"}
    assert found["Local"].values() == {"baseUrl": "http://localhost:8080", "token": ""}
    assert found["Local"].secret == ["token", "adminPassword"]
    assert collection.dotenv(shop) == {"baseUrl": "http://from-dotenv", "SHOP_KEY": "k-123"}
    staging = collection.Environment("Staging", [Entry("baseUrl", "https://staging")], ["key"])
    path = collection.write_environment(shop, staging)
    assert path.read_text() == "vars {\n  baseUrl: https://staging\n}\n\nvars:secret [\n  key\n]\n"
    found["Production"].vars.append(Entry("extra", "1"))
    collection.write_environment(shop, found["Production"])
    assert "  extra: 1\n" in (shop / "environments" / "Production.bru").read_text()


def test_a_new_collection_is_a_folder_with_its_marker(tmp_path):
    collection.make(tmp_path / "new", "New API")
    assert collection.name_of(tmp_path / "new") == "New API"
    assert collection.requests(tmp_path / "new") == []


# -- variables -------------------------------------------------------------------------------------------------


def test_variables_are_filled_in_bruno_s_order_and_the_missing_listed():
    scope = scope_for({"region": "request"},
                      [{"region": "collection", "apiVersion": "v1", "baseUrl": "collection-url"}, {"region": "folder"}],
                      {"baseUrl": "http://env", "apiVersion": "v2"}, {"KEY": "from-dotenv"}, {"KEY": "process", "HOME": "/h"})
    done = resolve("{{ baseUrl }}/{{apiVersion}}/{{region}}?k={{process.env.KEY}}&h={{process.env.HOME}}&x={{nope}}",
                   scope)
    assert done.text == "http://env/v2/request?k=from-dotenv&h=/h&x={{nope}}"
    assert done.missing == ["nope"]
    folder_only = scope_for({}, [{"region": "collection"}, {"region": "folder"}], {"region": "env"}, {}, {})
    assert resolve("{{region}}", folder_only).text == "folder"
    env_over_collection = scope_for({}, [{"region": "collection"}], {"region": "env"}, {}, {})
    assert resolve("{{region}}", env_over_collection).text == "env"


def test_a_value_is_filled_in_too_but_not_for_ever():
    scope = scope_for({"a": "{{b}}", "b": "{{c}}", "c": "done", "loop": "{{loop}}"}, [], {}, {}, {})
    assert resolve("{{a}}", scope).text == "done"
    assert "{{loop}}" in resolve("{{loop}}", scope).text
    assert names_in("{{a}} {{ b }} {{a}}") == ["a", "b"]


# -- curl -------------------------------------------------------------------------------------------------------


def test_a_curl_command_is_read_as_a_request():
    found = curl.parse("""curl -X PUT 'https://api.example.com/items/7?debug=1' \\
      -H 'Content-Type: application/json' -H "Authorization: Bearer abc" \\
      --data-raw '{"name":"x","n":2}' -s -L --compressed -o out.json""")
    assert found.method == "put" and found.url == "https://api.example.com/items/7?debug=1"
    assert found.query == [Entry("debug", "1")]
    assert [(h.key, h.value) for h in found.headers] == [("Content-Type", "application/json"),
                                                          ("Authorization", "Bearer abc")]
    assert found.body_kind == "json" and found.body == '{\n  "name": "x",\n  "n": 2\n}'


def test_curl_forms_auth_and_get_with_data():
    form = curl.parse("curl -u admin:s3cret -F file=@a.pdf -F note=paid https://x/upload")
    assert form.method == "post" and form.auth_mode == "basic"
    assert form.auth["basic"] == {"username": "admin", "password": "s3cret"}
    assert form.body_entries["multipart-form"] == [Entry("file", "@file(a.pdf)"), Entry("note", "paid")]
    urlencoded = curl.parse("curl https://x/login -d user=ada -d 'pass=a b'")
    assert urlencoded.body_kind == "form-urlencoded"
    assert urlencoded.body_entries["form-urlencoded"] == [Entry("user", "ada"), Entry("pass", "a b")]
    get = curl.parse("curl -G https://x/search -d q=nav")
    assert get.method == "get" and get.url == "https://x/search?q=nav" and get.body_kind == "none"
    as_json = curl.parse("curl --json '{\"a\":1}' https://x/j")
    assert as_json.method == "post" and as_json.body_kind == "json"
    assert {h.key for h in as_json.headers} == {"Content-Type", "Accept"}
    with pytest.raises(curl.CurlError):
        curl.parse("wget https://x")
    with pytest.raises(curl.CurlError):
        curl.parse("curl -s -L")


def test_a_request_is_written_as_curl_and_read_back_the_same():
    made = Request(name="x", method="post", url="https://x/a b?q=1", headers=[Entry("X-A", "it's")],
                   body_kind="json", body_text={"json": '{"k": "v"}'})
    command = curl.export(made)
    assert command.splitlines()[0] == "curl \\"
    again = curl.parse(command)
    assert (again.method, again.url, [(h.key, h.value) for h in again.headers]) == (
        "post", "https://x/a b?q=1", [("X-A", "it's")])
    assert again.body == '{\n  "k": "v"\n}'
    sent = curl.export(made, url="https://resolved", headers=[("Authorization", "Bearer t")], body=b"raw")
    assert "  https://resolved \\\n" in sent and "-H 'Authorization: Bearer t'" in sent and "--data-raw raw" in sent
