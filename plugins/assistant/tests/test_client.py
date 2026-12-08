"""The request each model gets, what a refusal or a cut answer becomes, and where the key comes from."""

from __future__ import annotations

import pytest

from navigator_plugin_assistant import client, keys


def test_opus_is_asked_with_its_effort_and_server_side_fallbacks(fake):
    answer = client.ask("system", "prompt", model="claude-opus-5-5", effort="medium", key="k")
    request = fake.sent[0]
    assert request["model"] == "claude-opus-5-5" and request["output_config"] == {"effort": "medium"}
    assert request["betas"] == [client.FALLBACK_BETA] and request["fallbacks"] == "default"
    assert "thinking" not in request  # always on for Opus 5.5: effort is the control
    assert request["messages"] == [{"role": "user", "content": "prompt"}] and request["system"] == "system"
    assert answer.text == "An answer." and not answer.cut and fake.keys == ["k"]


def test_haiku_has_no_fallbacks_and_a_schema_is_structured_output(fake):
    fake.reply = '{"command": "ls", "explanation": "lists"}'
    found = client.ask_json("s", "p", {"type": "object"}, model="claude-haiku-5-5", effort="low", key=None)
    request = fake.sent[0]
    assert "fallbacks" not in request and "betas" not in request
    assert request["output_config"] == {"effort": "low", "format": {"type": "json_schema", "schema": {"type": "object"}}}
    assert found == {"command": "ls", "explanation": "lists"}


def test_a_refusal_and_a_cut_answer(fake):
    fake.stop_reason = "refusal"
    with pytest.raises(client.Refused):
        client.ask("s", "p", model="claude-sonnet-5-5", effort="high", key=None)
    fake.stop_reason = "max_tokens"
    assert client.ask("s", "p", model="claude-sonnet-5-5", effort="high", key=None).cut


def test_no_credentials_anywhere_is_said(monkeypatch):
    import anthropic

    def no_auth(key):
        raise TypeError("Could not resolve authentication method. Expected one of api_key, auth_token, or credentials")

    monkeypatch.setattr(client, "make_client", no_auth)
    with pytest.raises(client.AssistantError, match="No API key"):
        client.ask("s", "p", model="claude-opus-5-5", effort="medium", key=None)
    assert anthropic  # the package is there; only the credentials are not


def test_the_key_comes_from_the_keyring_then_the_environment_then_the_settings(monkeypatch):
    from types import SimpleNamespace

    monkeypatch.setattr(keys, "settings", lambda: SimpleNamespace(api_key="from-ini"))
    monkeypatch.setattr(keys, "keyring_key", lambda: None)
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    assert keys.api_key() == "from-ini" and keys.where_kept() == "settings"
    monkeypatch.setenv("ANTHROPIC_API_KEY", "from-env")
    assert keys.api_key() == "from-env" and keys.where_kept() == "environment"
    monkeypatch.setattr(keys, "keyring_key", lambda: "from-keyring")
    assert keys.api_key() == "from-keyring" and keys.where_kept() == "keyring"
