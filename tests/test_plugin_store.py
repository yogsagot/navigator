"""The plugin store: wheels unpacked by Navigator itself, dependencies checked,
removals done at the next start with the plugin's data when asked, and
``nav plugin``."""

from __future__ import annotations

import base64
import hashlib
import io
import json
import os
import sqlite3
import sysconfig
import zipfile
from pathlib import Path

import pytest

from navigator.lib.plugins import Plugins, cli, store
from navigator.lib.plugins.wheel import WheelError, fits, open_wheel


@pytest.fixture(autouse=True)
def xdg(tmp_path, monkeypatch):
    """Every XDG directory the test's own."""
    for name in ("DATA", "CONFIG", "CACHE", "STATE"):
        monkeypatch.setenv(f"XDG_{name}_HOME", str(tmp_path / name.lower()))
    return tmp_path


def digest(data: bytes) -> str:
    return "sha256=" + base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode()


def make_wheel(folder: Path, name: str, version: str, files: dict[str, bytes | str], *, requires=(),
               tag: str = "py3-none-any", tamper: str = "", unrecorded: str = "") -> Path:
    """A wheel as a build backend writes one: ``WHEEL``, ``METADATA`` and a ``RECORD`` of every file."""
    dist_info = f"{name}-{version}.dist-info"
    members = {path: (data.encode() if isinstance(data, str) else data) for path, data in files.items()}
    members[f"{dist_info}/WHEEL"] = b"Wheel-Version: 1.0\nGenerator: test\nRoot-Is-Purelib: true\n"
    members[f"{dist_info}/METADATA"] = (f"Metadata-Version: 2.1\nName: {name}\nVersion: {version}\n"
                                        + "".join(f"Requires-Dist: {each}\n" for each in requires)).encode()
    record = "".join(f"{path},{digest(data)},{len(data)}\n" for path, data in members.items())
    record += f"{dist_info}/RECORD,,\n"
    if tamper:
        members[tamper] = members[tamper] + b"# changed after RECORD\n"
    if unrecorded:
        members[unrecorded] = b"x"
    members[f"{dist_info}/RECORD"] = record.encode()
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{name}-{version}-{tag}.whl"
    with zipfile.ZipFile(path, "w") as archive:
        for member, data in members.items():
            archive.writestr(member, data)
    return path


def plugin_files(plugin_id: str, version: str = "1.0", body: str = "", api: int = 1, extra: str = "") -> dict[str, str]:
    package = f"navigator_plugin_{plugin_id}"
    return {
        f"{package}/__init__.py": f"from navigator.plugin import Plugin\n{body}\nclass Thing(Plugin):\n    pass\n",
        f"{package}/plugin.toml": (f'id = "{plugin_id}"\nname = "{plugin_id}"\nversion = "{version}"\napi = {api}\n'
                                   f'entry = "{package}:Thing"\n{extra}'),
    }


def plugin_wheel(folder: Path, plugin_id: str, version: str = "1.0", **kwargs) -> Path:
    body = kwargs.pop("body", "")
    extra = kwargs.pop("extra", "")
    return make_wheel(folder, f"navigator_plugin_{plugin_id}", version,
                      plugin_files(plugin_id, version, body, extra=extra), **kwargs)


# -- wheels --------------------------------------------------------------------------------------------


def test_a_wheel_is_installed_and_the_loader_finds_it_there(tmp_path):
    path = plugin_wheel(tmp_path / "w", "alpha", body="VALUE = 7")
    outcome = store.install_wheels(path, have={})
    record = outcome.record
    assert (record.id, record.version, record.package) == ("alpha", "1.0", "navigator_plugin_alpha")
    assert (store.base() / "alpha" / "active").read_text().strip() == "1.0"
    kept = json.loads((record.path / store.RECORD).read_text())
    assert "navigator_plugin_alpha/plugin.toml" in kept["files"] and kept["unreviewed"] is True
    found = Plugins.discover(folder=tmp_path / "none", entry_points=[], store=store.active())
    found.register()
    assert found.get("alpha").state == "registered" and found.get("alpha").module.VALUE == 7
    assert found.get("alpha").source.startswith("installed alpha 1.0")


@pytest.mark.parametrize("break_it, why", [
    (dict(tamper="navigator_plugin_alpha/__init__.py"), "does not match its RECORD hash"),
    (dict(unrecorded="navigator_plugin_alpha/extra.py"), "is not in RECORD"),
    (dict(unrecorded="../outside.py"), "outside the plugin's directory"),
    (dict(tag="cp27-cp27mu-win_amd64"), "not Python"),
])
def test_a_broken_or_foreign_wheel_is_refused_and_nothing_is_left(tmp_path, break_it, why):
    path = plugin_wheel(tmp_path / "w", "alpha", **break_it)
    with pytest.raises(store.StoreError, match=why):
        store.install_wheels(path, have={})
    assert store.installed() == []
    assert not (store.base() / "alpha" / "1.0").exists()


def test_a_wheel_that_is_no_plugin_or_for_another_api_is_refused(tmp_path):
    plain = make_wheel(tmp_path, "helperlib", "1.0", {"helperlib/__init__.py": ""})
    with pytest.raises(store.StoreError, match="not a Navigator plugin"):
        store.install_wheels(plain, have={})
    files = plugin_files("alpha", api=99)
    future = make_wheel(tmp_path / "f", "navigator_plugin_alpha", "1.0", files)
    with pytest.raises(store.StoreError, match="plugin API 99"):
        store.install_wheels(future, have={})


def test_which_wheels_fit_this_python():
    machine = sysconfig.get_platform().replace("-", "_").replace(".", "_")

    def wheel(tag):
        return type("W", (), {"tags": tuple(tag.split("-")), "path": Path(f"x-1-{tag}.whl")})()

    assert fits(wheel("py3-none-any")) == ""
    assert fits(wheel("py2.py3-none-any")) == ""
    assert fits(wheel(f"cp38-abi3-{machine}")) == ""
    assert "not Python" in fits(wheel("cp27-cp27mu-any"))
    assert "built for cp38" in fits(wheel(f"cp38-cp38-{machine}"))
    assert "win_amd64" in fits(wheel("py3-none-win_amd64"))


def test_scripts_and_data_in_a_wheel_are_left_out_and_said(tmp_path):
    files = plugin_files("alpha")
    files["navigator_plugin_alpha-1.0.data/scripts/tool"] = "#!/bin/sh\n"
    files["navigator_plugin_alpha-1.0.data/purelib/helper_module.py"] = "X = 1\n"
    path = make_wheel(tmp_path, "navigator_plugin_alpha", "1.0", files)
    outcome = store.install_wheels(path, have={})
    assert any("scripts file tool is not installed" in note for note in outcome.notes)
    assert (outcome.record.lib / "helper_module.py").is_file() and not (outcome.record.lib / "tool").exists()


# -- dependencies --------------------------------------------------------------------------------------


def test_a_dependency_is_needed_given_and_unpacked_beside_the_plugin(tmp_path):
    path = plugin_wheel(tmp_path / "p", "alpha", requires=["Helper_Lib (>=1.0)", "docs-tool; extra == 'docs'"])
    with pytest.raises(store.StoreError, match="needs helper-lib >=1.0: give its wheel too"):
        store.install_wheels(path, have={})
    helper = make_wheel(tmp_path / "d", "helper_lib", "1.2", {"helper_lib/__init__.py": "V = 12\n"})
    spare = make_wheel(tmp_path / "d", "spare", "1.0", {"spare/__init__.py": ""})
    outcome = store.install_wheels(path, [helper, spare], have={})
    assert outcome.record.dependencies == [["helper_lib", "1.2"]]
    assert (outcome.record.lib / "helper_lib" / "__init__.py").is_file()
    assert any("spare-1.0-py3-none-any.whl is not needed" in note for note in outcome.notes)


def test_navigators_own_distribution_meets_a_need_and_another_version_is_refused(tmp_path):
    path = plugin_wheel(tmp_path / "p", "alpha", requires=["pygments~=2.10"])
    assert store.install_wheels(path, have={"pygments": "2.18.0"}).record.dependencies == []
    path = plugin_wheel(tmp_path / "q", "beta", requires=["pygments>=3"])
    with pytest.raises(store.StoreError, match="Navigator has 2.18.0"):
        store.install_wheels(path, have={"pygments": "2.18.0"})


def test_two_plugins_cannot_bring_two_versions_of_one_library(tmp_path):
    one = make_wheel(tmp_path / "d1", "helper_lib", "1.0", {"helper_lib/__init__.py": ""})
    two = make_wheel(tmp_path / "d2", "helper_lib", "2.0", {"helper_lib/__init__.py": ""})
    store.install_wheels(plugin_wheel(tmp_path / "a", "alpha", requires=["helper-lib"]), [one], have={})
    with pytest.raises(store.StoreError, match="differs from the 1.0 plugin alpha has"):
        store.install_wheels(plugin_wheel(tmp_path / "b", "beta", requires=["helper-lib"]), [two], have={})
    store.install_wheels(plugin_wheel(tmp_path / "c", "gamma", requires=["helper-lib"]), [one], have={})


# -- zips, versions, removal ---------------------------------------------------------------------------


@pytest.mark.parametrize("prefix", ["", "project-main/"])
def test_a_zip_of_the_package_installs(tmp_path, prefix):
    path = tmp_path / "alpha.zip"
    with zipfile.ZipFile(path, "w") as archive:
        for name, data in plugin_files("alpha").items():
            archive.writestr(prefix + name, data)
        archive.writestr(prefix + "README.md", "not the package")
    record = store.install_zip(path).record
    assert record.package == "navigator_plugin_alpha"
    assert (record.lib / "navigator_plugin_alpha" / "plugin.toml").is_file()
    assert not (record.lib / "README.md").exists()


def places(tmp_path: Path) -> store.Places:
    return store.Places(tmp_path / "config" / "navigator" / "navigator.ini",
                        tmp_path / "config" / "navigator" / "keybindings.ini", tmp_path / "navigator.db")


def test_a_newer_version_is_active_and_the_old_one_goes_at_the_next_start(tmp_path):
    store.install_wheels(plugin_wheel(tmp_path / "1", "alpha", "1.0"), have={})
    store.install_wheels(plugin_wheel(tmp_path / "2", "alpha", "1.1"), have={})
    assert store.find("alpha").version == "1.1" and (store.base() / "alpha" / "1.0").is_dir()
    store.apply_pending(places(tmp_path))
    assert not (store.base() / "alpha" / "1.0").exists() and (store.base() / "alpha" / "1.1").is_dir()


def test_a_running_plugin_updates_though_its_own_lib_is_on_sys_path(tmp_path, monkeypatch):
    # Loading a store plugin puts its lib/ on sys.path; its .dist-info there is not a pip install, and the
    # update was refused as "installed in Navigator's Python already (pip)".
    store.install_wheels(plugin_wheel(tmp_path / "1", "alpha", "1.0"), have={})
    monkeypatch.syspath_prepend(str(store.find("alpha").lib))
    assert "navigator-plugin-alpha" not in store.environment()
    assert store.install_wheels(plugin_wheel(tmp_path / "2", "alpha", "1.1")).record.version == "1.1"
    assert store.find("alpha").version == "1.1"


def test_removal_waits_for_the_next_start_and_a_purge_takes_exactly_the_plugins_data(tmp_path):
    from navigator.settings import cache_dir, data_dir

    store.install_wheels(plugin_wheel(tmp_path / "1", "alpha"), have={})
    store.install_wheels(plugin_wheel(tmp_path / "2", "alphabet"), have={})
    where = places(tmp_path)
    where.settings.parent.mkdir(parents=True)
    where.settings.write_text("[interface]\nlanguage = lv\n\n[plugin_alpha]\nx = 1\n\n[plugin_alpha_more]\ny = 2\n"
                              "\n[plugin_alphabet]\nz = 3\n")
    where.keybindings.write_text("[global]\ntoggle_console = ctrl+o\n[plugin_alpha]\n# Alpha\ngo = f5\n")
    with sqlite3.connect(where.database) as connection:
        connection.execute("CREATE TABLE _navml_schema (name TEXT PRIMARY KEY, schema TEXT, migrated TEXT)")
        for table in ("plugin_alpha_rows", "plugin_alphabet_rows", "bookmarks"):
            connection.execute(f"CREATE TABLE {table} (x)")
            connection.execute("INSERT INTO _navml_schema VALUES (?, 'x', '')", (table,))
    for place in (data_dir() / "plugin-data" / "alpha", cache_dir() / "plugin-cache" / "alpha"):
        place.mkdir(parents=True)
    store.mark_removal("alpha", purge=True)
    assert store.find("alpha").removing and [each.id for each in store.active()] == ["alphabet"]
    assert (store.base() / "alpha").is_dir()  # nothing done yet
    said = store.apply_pending(where)
    assert not (store.base() / "alpha").exists() and store.find("alphabet") is not None
    settings = where.settings.read_text()
    assert "[plugin_alpha]" not in settings and "[plugin_alpha_more]" not in settings
    assert "[plugin_alphabet]" in settings and "language = lv" in settings
    assert where.keybindings.read_text() == "[global]\ntoggle_console = ctrl+o\n"
    with sqlite3.connect(where.database) as connection:
        tables = {row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
        schema = {row[0] for row in connection.execute("SELECT name FROM _navml_schema")}
    assert "plugin_alpha_rows" not in tables | schema and {"plugin_alphabet_rows", "bookmarks"} <= tables & schema
    assert not (data_dir() / "plugin-data" / "alpha").exists()
    assert "plugin alpha: removed with its data" in said
    assert not (store.base() / store.PENDING).exists()


def test_removal_without_purge_keeps_the_data_and_installing_again_calls_it_off(tmp_path):
    store.install_wheels(plugin_wheel(tmp_path / "1", "alpha"), have={})
    where = places(tmp_path)
    where.settings.parent.mkdir(parents=True)
    where.settings.write_text("[plugin_alpha]\nx = 1\n")
    store.mark_removal("alpha")
    store.install_wheels(plugin_wheel(tmp_path / "1", "alpha"), have={})
    assert not store.find("alpha").removing
    store.mark_removal("alpha")
    store.apply_pending(where)
    assert store.find("alpha") is None and "[plugin_alpha]" in where.settings.read_text()


def test_a_store_others_can_write_to_is_not_loaded(tmp_path):
    store.install_wheels(plugin_wheel(tmp_path / "1", "alpha"), have={})
    os.chmod(store.base(), 0o777)
    with pytest.raises(store.StoreError, match="can be written by others"):
        store.active()
    with pytest.raises(store.StoreError, match="can be written by others"):
        store.install_wheels(plugin_wheel(tmp_path / "2", "beta"), have={})


# -- nav plugin ----------------------------------------------------------------------------------------


def run(*argv: str, ask=lambda question: True) -> tuple[int, str]:
    out = io.StringIO()
    return cli.main(list(argv), out=out, ask=ask), out.getvalue()


def test_nav_plugin_installs_lists_disables_and_removes(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "environment", lambda: {})
    path = plugin_wheel(tmp_path / "w", "alpha")
    status, said = run("install", str(path), ask=lambda question: False)
    assert status == 1 and "Not installed" in said and store.installed() == []
    status, said = run("install", str(path))
    assert status == 0 and "alpha 1.0 installed. It takes effect when Navigator next starts." in said
    status, said = run("list")
    assert said.split()[:3] == ["alpha", "1.0", "enabled"]
    status, said = run("info", "alpha")
    assert "reviewed:     no" in said and "needs:        nothing" in said
    run("disable", "alpha")
    ini = tmp_path / "config" / "navigator" / "navigator.ini"
    assert "disabled = alpha" in ini.read_text()
    assert run("list")[1].split()[:3] == ["alpha", "1.0", "disabled"]
    assert "already" in run("disable", "alpha")[1]
    run("enable", "alpha")
    assert "alpha" not in ini.read_text()
    status, said = run("remove", "--purge", "alpha")
    assert "will be removed with its settings and data" in said
    assert "remove at next start" in run("list")[1]
    status, _ = run("remove", "beta")
    assert status == 1


def test_nav_plugin_is_a_command_only_with_a_verb(monkeypatch):
    from navigator.__main__ import main

    assert cli.wants(["plugin", "list"]) and cli.wants(["plugin", "--help"])
    assert not cli.wants(["plugin"]) and not cli.wants(["plugin", "other-dir"])
    # Its own options before the verb (found by running `nav plugin --index URL search` for real).
    assert cli.wants(["plugin", "--index", "file:///x/index.json", "search", "git"])
    assert cli.wants(["plugin", "--config=/x.ini", "--index", "u", "install", "git"])
    assert not cli.wants(["plugin", "--index", "u"]) and not cli.wants(["plugin", "--index", "u", "somedir"])
    seen = []
    monkeypatch.setattr(cli, "main", lambda argv: seen.append(argv) or 0)
    assert main(["plugin", "list"]) == 0 and seen == [["list"]]


def test_only_https_addresses_are_fetched(tmp_path):
    with pytest.raises(store.StoreError, match="only https"):
        cli._fetch("http://example.org/x.whl", io.StringIO())
    with pytest.raises(store.StoreError, match="does not end in"):
        cli._fetch("https://example.org/download?id=3", io.StringIO())


def test_the_wheel_reader_refuses_what_is_not_a_wheel(tmp_path):
    bad = tmp_path / "notes-1.0-py3-none-any.whl"
    bad.write_text("not a zip")
    with pytest.raises(WheelError, match="not a zip"):
        open_wheel(bad)
    with pytest.raises(WheelError, match="not named as a wheel"):
        open_wheel(tmp_path / "plain.zip")
