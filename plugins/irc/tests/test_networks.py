"""The networks kept in networks.toml, and their passwords kept in the keyring."""

from __future__ import annotations

import sys
import types

import pytest

from navigator_plugin_irc import networks
from navigator_plugin_irc.networks import Network, Server, dumps, load, loads, save


def test_a_server_is_read_as_mirc_s_server_command_takes_it():
    assert Server.parse("irc.libera.chat") == Server("irc.libera.chat", 6697, True)
    assert Server.parse("irc.example.net:6667") == Server("irc.example.net", 6667, False)
    assert Server.parse("irc.example.net:+7000") == Server("irc.example.net", 7000, True)
    assert Server.parse(" irc.example.net:6697 ") == Server("irc.example.net", 6697, True)
    assert str(Server("h", 6697, True)) == "h:+6697" and str(Server("h", 6667, False)) == "h:6667"


def test_networks_round_trip_through_their_file(tmp_path):
    kept = [
        Network("Libera.Chat", [Server("irc.libera.chat"), Server("irc.eu.libera.chat", 6667, False, False)],
                nick="me", alternates=["me_", "me__"], user="u", realname='Real "Quoted" Name', sasl="plain",
                account="acct", autojoin=["#navigator", "#secret key"], commands=["/mode me +x"],
                auto_connect=True),
        Network("Local", [Server("127.0.0.1", 6667, False)], nick="tester", nickserv=True),
    ]
    save(tmp_path, kept)
    assert load(tmp_path) == kept
    text = (tmp_path / "networks.toml").read_text()
    assert "password" not in text.lower() or "passwords are in the keyring" in text
    assert not (tmp_path / "networks.toml.tmp").exists()


def test_no_file_is_no_networks(tmp_path):
    assert load(tmp_path) == []


def test_a_hand_edited_file_keeps_what_it_can():
    text = '''
[[network]]
name = "Good"
nick = "me"
auto_connect = "yes"      # the wrong kind: left at its default
unknown = 1               # not ours: left out

[[network.server]]
host = "irc.example.net"
port = 6667
tls = false

[[network.server]]
port = 1                  # no host: left out

[[network]]
nick = "nameless"         # no name: left out
'''
    found = loads(text)
    assert found == [Network("Good", [Server("irc.example.net", 6667, False)], nick="me")]


def test_dumps_writes_strings_toml_reads_back():
    network = Network("Ünicode \\ net", nick="naïve", realname="tab\there")
    assert loads(dumps([network])) == [network]


@pytest.fixture
def keyring(monkeypatch):
    """A keyring in a dict, as the ``keyring`` package's three calls see it."""
    kept: dict[tuple[str, str], str] = {}
    fake = types.SimpleNamespace(
        get_password=lambda service, account: kept.get((service, account)),
        set_password=lambda service, account, value: kept.__setitem__((service, account), value),
        delete_password=lambda service, account: kept.pop((service, account)),
    )
    monkeypatch.setitem(sys.modules, "keyring", fake)
    monkeypatch.setattr("navigator.lib.drives.credentials.keyring_available", lambda: True)
    return kept


def test_passwords_are_kept_in_the_keyring_by_network_and_kind(keyring):
    assert networks.put_password("Libera.Chat", "sasl", "s3cret") is None
    assert networks.password("Libera.Chat", "sasl") == "s3cret"
    assert networks.password("Libera.Chat", "nickserv") is None
    assert ("navigator-fm", "plugin_irc:Libera.Chat:sasl") in keyring
    assert networks.put_password("Libera.Chat", "sasl", "") is None
    assert networks.password("Libera.Chat", "sasl") is None


def test_with_no_keyring_nothing_is_kept(monkeypatch):
    monkeypatch.setattr("navigator.lib.drives.credentials.keyring_available", lambda: False)
    assert networks.password("Net", "server") is None
    assert networks.put_password("Net", "server", "x") == "no keyring is installed"
