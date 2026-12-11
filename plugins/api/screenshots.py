"""The api plugin's Help picture, painted by Navigator's ``tools/screenshot.py`` with the plugin loaded
(``scenes(tool)``): written to ``navigator_plugin_api/docs/en/shots/api-request.svg`` and ``.ans``.  Beside
the package, so never in its wheel.  Nothing is sent: the answer shown is made here, so the picture is the
same on every machine."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

COLLECTION = {
    "bruno.json": json.dumps({"version": "1", "name": "Shop API", "type": "collection"}, indent=2) + "\n",
    "environments/Local.bru": "vars {\n  baseUrl: http://localhost:8080\n}\n",
    "environments/Production.bru": "vars {\n  baseUrl: https://api.example.com\n}\n",
    "users/create-user.bru": (
        "meta {\n  name: Create user\n  type: http\n  seq: 1\n}\n\n"
        "post {\n  url: {{baseUrl}}/v1/users?notify=true\n  body: json\n  auth: bearer\n}\n\n"
        "params:query {\n  notify: true\n}\n\n"
        "headers {\n  Accept: application/json\n  ~X-Debug: 1\n}\n\n"
        "auth:bearer {\n  token: {{token}}\n}\n\n"
        'body:json {\n  {\n    "name": "Ada Lovelace",\n    "email": "ada@example.com"\n  }\n}\n'
    ),
}

ANSWER = {"id": 1042, "name": "Ada Lovelace", "email": "ada@example.com", "created": "2026-12-11T10:34:05Z",
          "roles": ["editor"]}


async def _request(app: Any, tool: Any) -> Any:
    from navigator_plugin_api import send
    from navigator_plugin_api.windows import open_request

    for name, text in COLLECTION.items():
        path = Path("shop") / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    tool.pinned(Path("shop"))
    window = await open_request(app.shell.desktop, Path("shop/users/create-user.bru").resolve(),
                                environment="Local")
    tool._placed(app, window, 84, 26)
    body = json.dumps(ANSWER).encode()
    window.show_response(send.Response(201, "Created", "HTTP/1.1",
                                       [("content-type", "application/json"), ("content-length", str(len(body)))],
                                       body, False, 0.042, "http://localhost:8080/v1/users?notify=true"))
    window.missing_note.text = "Not set: token"
    await tool._until(lambda: window.response_viewer.size > 0)
    return window


def scenes(tool: Any) -> list[Any]:
    """The plugin's scenes, made with *tool*'s ``Scene``."""
    return [tool.Scene("api-request", lambda app: _request(app, tool), size=(90, 30))]
