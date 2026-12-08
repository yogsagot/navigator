"""The assistant plugin's tests: run from Navigator's repository root (``pytest plugins/assistant/tests``)
or from ``plugins/assistant``.  No request reaches Anthropic: ``client.make_client`` is replaced by
:class:`FakeClient`, which records what would have been sent and answers as told."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_assistant"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent / "git"))  # the git plugin, for its message-source API
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

pytest.importorskip("anthropic")


class FakeClient:
    """Stands in for ``anthropic.Anthropic``: every request kept in :attr:`sent`, answered with :attr:`reply`."""

    def __init__(self) -> None:
        self.sent: list[dict] = []
        self.keys: list = []
        self.reply = "An answer."
        self.stop_reason = "end_turn"
        fake = self

        class _Messages:
            def create(self, **request):
                fake.sent.append(request)
                return SimpleNamespace(stop_reason=fake.stop_reason, stop_details=None, model=request["model"],
                                       content=[SimpleNamespace(type="thinking", thinking=""),
                                                SimpleNamespace(type="text", text=fake.reply)])

        self.messages = _Messages()
        self.beta = SimpleNamespace(messages=_Messages())


@pytest.fixture
def fake(monkeypatch):
    """The fake client, put where the plugin makes its client; the session's consent forgotten."""
    from navigator_plugin_assistant import actions, client

    made = FakeClient()

    def make(key):
        made.keys.append(key)
        return made

    monkeypatch.setattr(client, "make_client", make)
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    actions.Session.allowed = False
    return made


def command_json(command: str, explanation: str) -> str:
    return json.dumps({"command": command, "explanation": explanation})
