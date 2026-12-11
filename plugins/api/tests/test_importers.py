"""Importers: a Postman v2.1 collection and an OpenAPI 3 document made Bruno collections on the disk."""

from __future__ import annotations

import json

import pytest

from conftest import FIXTURES, IDLE, PACKAGE, Until, plugin_app, run_app

from navigator_plugin_api import bru, collection
from navigator_plugin_api.bru import Entry
from navigator_plugin_api.importers import openapi, postman
from navigator_plugin_api.importers.write import safe_name, write


# -- Postman --------------------------------------------------------------------------------------------------


def test_a_postman_collection_becomes_folders_of_requests(tmp_path):
    tree = postman.load(FIXTURES / "postman.json")
    assert tree.count() == 6
    root = write(tree, tmp_path)
    assert root.name == "Store - Admin" and collection.name_of(root) == "Store / Admin"
    top = collection.requests(root)
    assert [(item.name, item.folder) for item in top] == [("Products", True), ("Login", False), ("Upload", False),
                                                          ("Search", False)]
    products = top[0]
    assert [item.name for item in products.children] == ["List products", "Create product", "Get product"]
    settings = bru.loads((root / "collection.bru").read_text())
    assert settings.value("auth", "mode") == "bearer" and settings.value("auth:bearer", "token") == "{{token}}"
    assert settings.dict("vars:pre-request") == [Entry("baseUrl", "https://store.example.com"),
                                                 Entry("old", "x", enabled=False)]
    assert settings.text("docs") == "The store's admin API."
    folder = bru.loads((root / "Products" / "folder.bru").read_text())
    assert folder.value("meta", "name") == "Products" and folder.value("auth", "mode") == "apikey"
    assert folder.value("auth:apikey", "key") == "X-Api-Key"


def test_postman_requests_keep_their_parts(tmp_path):
    root = write(postman.load(FIXTURES / "postman.json"), tmp_path)
    listing, _ = collection.load(root / "Products" / "List products.bru")
    assert listing.url == "{{baseUrl}}/products?page=1&size=20" and listing.auth_mode == "inherit"
    assert listing.query == [Entry("page", "1"), Entry("size", "20"), Entry("sort", "name", enabled=False)]
    assert listing.headers == [Entry("Accept", "application/json"), Entry("X-Trace", "1", enabled=False)]
    created, _ = collection.load(root / "Products" / "Create product.bru")
    assert created.method == "post" and created.body_kind == "json" and created.body == '{"name": "Lamp"}'
    assert created.docs == "Makes a product."
    one, _ = collection.load(root / "Products" / "Get product.bru")
    assert one.auth_mode == "none" and one.path_params == [Entry("id", "7")]
    login, _ = collection.load(root / "Login.bru")
    assert login.auth_mode == "basic" and login.auth["basic"] == {"username": "admin", "password": "{{password}}"}
    assert login.body_entries["form-urlencoded"] == [Entry("remember", "yes"), Entry("debug", "1", enabled=False)]
    upload, _ = collection.load(root / "Upload.bru")
    assert upload.body_entries["multipart-form"] == [Entry("file", "@file(/tmp/a.png)"), Entry("caption", "hi")]
    search, _ = collection.load(root / "Search.bru")
    assert json.loads(search.body) == {"query": "{ products { id } }", "variables": {"n": 3}}


def test_what_is_not_postman_is_said(tmp_path):
    (tmp_path / "x.json").write_text('{"openapi": "3.0.0"}')
    with pytest.raises(postman.PostmanError, match="not a Postman collection"):
        postman.load(tmp_path / "x.json")
    (tmp_path / "bad.json").write_text("{")
    with pytest.raises(postman.PostmanError):
        postman.load(tmp_path / "bad.json")


# -- OpenAPI ----------------------------------------------------------------------------------------------------


def test_an_openapi_document_becomes_a_request_per_operation(tmp_path):
    tree = openapi.load(FIXTURES / "openapi.yaml")
    assert tree.count() == 6
    root = write(tree, tmp_path)
    assert root.name == "Pet Store"
    top = collection.requests(root)
    assert [(item.name, item.folder) for item in top] == [("pets", True), ("Health", False), ("photos", True)]
    assert [item.name for item in top[0].children] == ["List pets", "Add a pet", "showPet", "Remove a pet"]
    environments = {env.name: env for env in collection.environments(root)}
    assert environments["Production"].values()["baseUrl"] == "https://eu.petstore.example.com/v1"
    assert environments["Server 2"].values()["baseUrl"] == "http://localhost:8080/v1"
    assert environments["Production"].secret == ["token", "apiKey"]
    settings = bru.loads((root / "collection.bru").read_text())
    assert settings.value("auth", "mode") == "bearer" and settings.value("auth:bearer", "token") == "{{token}}"


def test_openapi_operations_keep_parameters_bodies_and_auth(tmp_path):
    root = write(openapi.load(FIXTURES / "openapi.yaml"), tmp_path)
    listing, _ = collection.load(root / "pets" / "List pets.bru")
    assert listing.url == "{{baseUrl}}/pets?species=cat" and listing.auth_mode == "inherit"
    assert listing.query == [Entry("limit", "20", enabled=False), Entry("species", "cat")]
    assert listing.headers == [Entry("X-Request-Id", "", enabled=False)]
    added, _ = collection.load(root / "pets" / "Add a pet.bru")
    assert json.loads(added.body) == {"name": "Rex", "tag": "string", "born": "2024-01-01", "vaccinated": False,
                                      "owners": [{"email": "user@example.com"}]}
    shown, _ = collection.load(root / "pets" / "showPet.bru")
    assert shown.url == "{{baseUrl}}/pets/:petId" and shown.path_params == [Entry("petId", "42")]
    removed, _ = collection.load(root / "pets" / "Remove a pet.bru")
    assert removed.auth_mode == "apikey" and removed.auth["apikey"]["key"] == "X-API-Key"
    health, _ = collection.load(root / "Health.bru")
    assert health.auth_mode == "none"
    photo, _ = collection.load(root / "photos" / "Upload a photo.bru")
    assert photo.body_entries["multipart-form"] == [Entry("photo", "@file()"), Entry("caption", "cute")]


def test_openapi_json_and_what_is_not_openapi(tmp_path):
    import yaml

    data = yaml.safe_load((FIXTURES / "openapi.yaml").read_text())
    (tmp_path / "spec.json").write_text(json.dumps(data))
    assert openapi.load(tmp_path / "spec.json").count() == 6
    (tmp_path / "swagger.json").write_text('{"swagger": "2.0", "paths": {}}')
    with pytest.raises(openapi.OpenApiError, match="not an OpenAPI 3"):
        openapi.load(tmp_path / "swagger.json")


# -- writing ----------------------------------------------------------------------------------------------------


def test_names_are_made_safe_and_a_taken_folder_is_not_overwritten(tmp_path):
    assert safe_name("a/b: c?") == "a-b- c-" and safe_name("...") == "untitled" and len(safe_name("x" * 200)) == 80
    first = write(postman.load(FIXTURES / "postman.json"), tmp_path)
    second = write(postman.load(FIXTURES / "postman.json"), tmp_path)
    assert (first.name, second.name) == ("Store - Admin", "Store - Admin 2")


def test_the_menu_imports_the_file_under_the_cursor(tmp_path):
    from navkit.events import KeyEvent
    from navigator.widgets.shell.edit_line_dialog import EditLineDialog
    from navigator_plugin_api.commands import ImportOpenApi

    (tmp_path / "petstore.yaml").write_text((FIXTURES / "openapi.yaml").read_text())
    app = plugin_app(PACKAGE, size=(120, 40), directory=tmp_path)
    seen = {}
    toasts = []

    def to_file(app):
        panel = app.manager.active_panel
        panel.cursor = next(n for n, entry in enumerate(panel.items) if entry.name == "petstore.yaml")
        app.shell.toast = lambda text, **kw: toasts.append(text)

    run_app(app, [Until(lambda a: a.plugins.get("api").state == "started"), Until(lambda a: a.manager.left.items),
                  to_file, lambda a: a.spawn(a.run_command(ImportOpenApi())),
                  Until(lambda a: isinstance(a.modal, EditLineDialog), timeout=5.0),
                  lambda a: seen.update(seeded=a.modal.line.value), KeyEvent("enter"),
                  Until(lambda a: toasts, timeout=5.0), IDLE])
    assert seen["seeded"] == str(tmp_path / "petstore.yaml")
    assert toasts == ["6 requests imported into Pet Store"]
    assert (tmp_path / "Pet Store" / "bruno.json").is_file()
