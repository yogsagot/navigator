"""The plugin index: read, fetched (and verified), searched, installed and updated
from; and the builder the index repository's CI runs (``tools/plugin_index``)."""

from __future__ import annotations

import importlib.util
import io
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

from navigator.lib.plugins import cli, index, store
from navigator.lib.plugins.wheel import sha256_of
from tests.test_plugin_store import make_wheel, plugin_wheel

ROOT = Path(__file__).resolve().parent.parent
#: The real lookup, before the fixture puts "no key shipped" in its place.
SHIPPED_KEY = index.shipped_key


@pytest.fixture(autouse=True)
def xdg(tmp_path, monkeypatch):
    for name in ("DATA", "CONFIG", "CACHE", "STATE"):
        monkeypatch.setenv(f"XDG_{name}_HOME", str(tmp_path / name.lower()))
    monkeypatch.setattr(index, "shipped_key", lambda: None)
    monkeypatch.setattr(store, "environment", lambda: {})


def release(path: Path, version: str, *, api=1, navigator="", locks=None) -> dict:
    return {"version": version, "api": api, "navigator": navigator,
            "wheel": {"url": path.as_uri(), "sha256": sha256_of(path), "size": path.stat().st_size},
            "locks": [{"python": "3.12", "platform": "any", "dependencies": []},
                      {"python": "3.13", "platform": "any", "dependencies": []},
                      {"python": "3.14", "platform": "any", "dependencies": []}] if locks is None else locks}


def write_index(tmp_path: Path, plugins: dict) -> str:
    path = tmp_path / "published" / "index.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"schema": 1, "generated": "2026-12-07T00:00:00Z", "plugins": plugins}))
    return path.as_uri()


def entry(*releases: dict, name="Alpha", description="Does alpha things") -> dict:
    return {"name": name, "description": description, "license": "MIT", "maintainers": ["A"],
            "versions": list(releases)}


# -- reading -------------------------------------------------------------------------------------------


def test_an_index_of_another_schema_or_none_is_refused_and_a_bad_entry_left_out():
    with pytest.raises(index.IndexError_, match="schema 2"):
        index.parse({"schema": 2, "plugins": {}})
    with pytest.raises(index.IndexError_, match="not a plugin index"):
        index.parse([1, 2])
    read = index.parse({"schema": 1, "plugins": {"good": {"versions": []}, "bad": {"versions": [{"no": 1}]},
                                                 "Not_An_Id": {}}})
    assert list(read.plugins) == ["good"] and len(read.notes) == 2


def test_an_entrys_category_and_tags_are_found_by_search():
    read = index.parse({"schema": 1, "plugins": {
        "alpha": {**entry(), "category": "development", "tags": ["vcs", "commit"]},
        "beta": {**entry(name="Beta", description="Beta things"), "category": "games"},
        "gamma": {**entry(name="Gamma", description="Gamma"), "category": "teleportation"},  # a newer Navigator's
        "delta": entry(name="Delta", description="Delta")}})  # an index written before categories
    assert read.plugins["alpha"].tags == ("vcs", "commit") and read.plugins["delta"].category == ""
    assert read.plugins["gamma"].category == "other"
    assert [e.id for e in read.search("commit")] == ["alpha"]  # a tag
    assert [e.id for e in read.search("", "games")] == ["beta"]
    assert [e.id for e in read.search("things", "development")] == ["alpha"]
    assert read.categories() == ["development", "games", "other"]  # CATEGORIES' order


def test_usable_releases_speak_the_api_fit_navigator_and_have_a_lock():
    def made(version, api=1, navigator="", locks=(("3.12", "any"),)):
        return index.Release(version, api, navigator, "u", "s", 0,
                             tuple(index.Lock(python, platform) for python, platform in locks))

    plugin = index.Entry("alpha", "Alpha", releases=(
        made("1.0"), made("2.0", api=9), made("1.5", navigator=">=99"), made("1.2", locks=(("3.11", "any"),)),
        made("1.1", locks=(("3.12", "linux_x86_64"),))))
    usable = plugin.usable(version="0.0.5", apis={1}, python="3.12", machine="linux_x86_64")
    assert [each.version for each in usable] == ["1.1", "1.0"]
    assert [each.version for each in plugin.usable(version="0.0.5", apis={1}, python="3.12",
                                                   machine="linux_aarch64")] == ["1.0"]


def test_fetch_takes_the_first_address_that_answers_and_says_it_is_unverified(tmp_path):
    address = write_index(tmp_path, {"alpha": entry()})
    with pytest.raises(index.IndexError_, match="only https:// and file://"):
        index.fetch(["http://example.org/index.json"])
    found = index.fetch([(tmp_path / "missing.json").as_uri(), address])
    assert found.address == address and list(found.plugins) == ["alpha"]
    assert not found.verified and "ships no key" in found.notes[0]


@pytest.mark.skipif(shutil.which("gpg") is None, reason="gpg is not installed")
def test_a_signed_index_is_verified_and_a_tampered_one_refused(tmp_path):
    # Under /tmp: on macOS gpg-agent's sockets go in the home, and under
    # pytest's directory there their paths pass a socket's 104 characters.
    home = Path(tempfile.mkdtemp(prefix="gnupg-", dir="/tmp"))
    home.chmod(0o700)
    gpg = ["gpg", "--homedir", str(home), "--batch", "--quiet", "--passphrase", "", "--pinentry-mode", "loopback"]
    try:
        subprocess.run([*gpg, "--quick-gen-key", "Index <index@example.org>", "ed25519", "sign", "never"],
                       check=True, capture_output=True)
        key = tmp_path / "key.asc"
        key.write_bytes(subprocess.run([*gpg, "--armor", "--export"], check=True, capture_output=True).stdout)
        data = b'{"schema": 1, "plugins": {}}'
        (tmp_path / "data").write_bytes(data)
        signature = subprocess.run([*gpg, "--armor", "--detach-sign", "--output", "-", str(tmp_path / "data")],
                                   check=True, capture_output=True).stdout
        assert index.verify(data, signature, key) == (True, "")
        with pytest.raises(index.IndexError_, match="does not match"):
            index.verify(data + b" ", signature, key)
        assert index.verify(data, None, key) == (False, "the plugin index is not signed")
    finally:
        subprocess.run(["gpgconf", "--homedir", str(home), "--kill", "all"], capture_output=True, check=False)
        shutil.rmtree(home, ignore_errors=True)


# -- installing and updating ---------------------------------------------------------------------------


def test_install_by_id_downloads_checks_and_installs_reviewed_with_its_lock(tmp_path):
    helper = make_wheel(tmp_path / "d", "helper_lib", "1.2", {"helper_lib/__init__.py": ""})
    plugin = plugin_wheel(tmp_path / "p", "alpha", requires=["helper-lib"])
    dependency = {"name": "helper_lib", "version": "1.2", "url": helper.as_uri(), "sha256": sha256_of(helper)}
    locks = [{"python": python, "platform": "any", "dependencies": [dependency]} for python in ("3.12", "3.13", "3.14")]
    found = index.parse(json.loads(Path(write_index(tmp_path, {"alpha": entry(release(plugin, "1.0", locks=locks))})
                                        .removeprefix("file://")).read_text()))
    outcome = index.install(found, "alpha", have={})
    record = outcome.record
    assert record.source == "index:alpha" and record.unreviewed is False
    assert record.dependencies == [["helper_lib", "1.2"]]
    with pytest.raises(index.IndexError_, match="has no beta"):
        index.install(found, "beta", have={})
    with pytest.raises(index.IndexError_, match="has no alpha 9.9"):
        index.install(found, "alpha", "9.9", have={})


def test_a_wheel_that_is_not_what_the_index_pinned_is_refused(tmp_path):
    plugin = plugin_wheel(tmp_path / "p", "alpha")
    pinned = release(plugin, "1.0")
    pinned["wheel"]["sha256"] = "0" * 64
    found = index.parse({"schema": 1, "plugins": {"alpha": entry(pinned)}})
    with pytest.raises(index.IndexError_, match="not the file the index pinned"):
        index.install(found, "alpha", have={})
    assert store.installed() == []


def test_updates_are_for_what_the_index_installed(tmp_path):
    one = plugin_wheel(tmp_path / "1", "alpha", "1.0")
    two = plugin_wheel(tmp_path / "2", "alpha", "1.1")
    found = index.parse({"schema": 1, "plugins": {"alpha": entry(release(one, "1.0")),
                                                  "beta": entry(release(plugin_wheel(tmp_path / "b", "beta"), "1.0"))}})
    index.install(found, "alpha", have={})
    store.install_wheels(plugin_wheel(tmp_path / "f", "beta", "0.5"), have={})  # from a file
    assert index.updates(found) == []
    newer = index.parse({"schema": 1, "plugins": {"alpha": entry(release(one, "1.0"), release(two, "1.1")),
                                                  "beta": entry(release(plugin_wheel(tmp_path / "b", "beta"), "1.0"))}})
    assert [(record.id, each.version) for record, each in index.updates(newer)] == [("alpha", "1.1")]


def run(*argv: str) -> tuple[int, str]:
    out = io.StringIO()
    return cli.main(list(argv), out=out, ask=lambda question: False), out.getvalue()


def test_nav_plugin_search_install_and_update_from_the_index(tmp_path):
    one = plugin_wheel(tmp_path / "1", "alpha", "1.0")
    address = write_index(tmp_path, {"alpha": entry(release(one, "1.0")),
                                     "beta": entry(release(plugin_wheel(tmp_path / "b", "beta"), "1.0", api=9),
                                                   name="Beta", description="Other")})
    status, said = run("--index", address, "search", "alpha")
    assert status == 0 and "alpha" in said and "1.0" in said and "beta" not in said
    assert "no release for this Navigator" in run("--index", address, "search", "beta")[1]
    status, said = run("--index", address, "install", "alpha")  # no question: the index vouches for it
    assert status == 0 and "alpha 1.0 installed from the plugin index" in said
    assert "(installed: 1.0)" in run("--index", address, "search")[1]
    assert "up to date" in run("--index", address, "update")[1]
    two = plugin_wheel(tmp_path / "2", "alpha", "1.1")
    address = write_index(tmp_path, {"alpha": entry(release(one, "1.0"), release(two, "1.1"))})
    status, said = run("--index", address, "update")
    assert status == 0 and "alpha 1.0 -> 1.1" in said and store.find("alpha").version == "1.1"
    status, _ = run("--index", address, "install", "gamma")
    assert status == 1


def test_nav_plugin_search_by_category_and_tag_and_info_says_them(tmp_path):
    one = plugin_wheel(tmp_path / "1", "alpha", "1.0", extra='category = "games"\ntags = ["cards"]\n')
    address = write_index(tmp_path, {
        "alpha": {**entry(release(one, "1.0")), "category": "games", "tags": ["cards"]},
        "beta": {**entry(release(plugin_wheel(tmp_path / "b", "beta"), "1.0"), name="Beta", description="Other"),
                 "category": "system"}})
    status, said = run("--index", address, "search", "--category", "games")
    assert status == 0 and "alpha" in said and "[games]" in said and "tags: cards" in said and "beta" not in said
    assert "alpha" in run("--index", address, "search", "cards")[1]  # a tag
    assert "Nothing in the plugin index has any plugin in ai." in run("--index", address, "search", "--category",
                                                                       "ai")[1]
    assert run("--index", address, "search", "--category", "nonsense")[0] == 2
    said = run("search", "--categories")[1]
    assert "development      Development" in said and "games            Games" in said
    run("--index", address, "install", "alpha")
    said = run("info", "alpha")[1]
    assert "category:     games (Games)" in said and "tags:         cards" in said


def test_the_index_addresses_come_from_the_settings_else_the_published_ones():
    from navigator.settings import Settings

    settings = Settings()
    assert index.addresses(settings) == list(index.DEFAULT_INDEXES)
    settings.extras["plugins"] = {"index": "https://a.example/index.json, file:///mirror/index.json"}
    assert index.addresses(settings) == ["https://a.example/index.json", "file:///mirror/index.json"]


# -- the builder ---------------------------------------------------------------------------------------


def builder():
    spec = importlib.util.spec_from_file_location("build_index", ROOT / "tools" / "plugin_index" / "build_index.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["build_index"] = module  # its dataclasses look their module up there
    spec.loader.exec_module(module)
    return module


class FakeSources:
    def __init__(self, releases):
        self.found, self.fetched = releases, []

    def releases(self, source):
        return self.found[source]

    def download(self, url, target):
        self.fetched.append(url)
        shutil.copy(Path(url.removeprefix("file://")), target)


class FakeLocker:
    def lock(self, wheel, python, platform):
        return [] if python != "3.14" else None


def test_the_builder_checks_each_release_and_writes_what_the_client_reads(tmp_path):
    build = builder()
    entries = tmp_path / "entries"
    entries.mkdir()
    (entries / "alpha.toml").write_text('source = "pypi:alpha"\nmaintainers = ["A"]\nreviewed = "1.1"\n')
    (entries / "beta.toml").write_text('source = "pypi:beta"\nreviewed = "*"\n')
    good = plugin_wheel(tmp_path / "1", "alpha", "1.0", extra='category = "games"\ntags = ["cards"]\n')
    later = plugin_wheel(tmp_path / "2", "alpha", "1.1", requires=["navigator-fm"])
    unread = plugin_wheel(tmp_path / "3", "alpha", "1.2")
    misnamed = plugin_wheel(tmp_path / "4", "gamma", "1.0")
    sources = FakeSources({
        "pypi:alpha": [build.Found("1.0", good.as_uri(), sha256_of(good)),
                       build.Found("1.1", later.as_uri(), sha256_of(later)),
                       build.Found("1.2", unread.as_uri(), sha256_of(unread))],
        "pypi:beta": [build.Found("1.0", misnamed.as_uri(), sha256_of(misnamed))],
    })
    report = []
    built = build.build(entries, sources=sources, locker=FakeLocker(), platforms=["linux_x86_64"], report=report)
    assert list(built["plugins"]) == ["alpha"]
    alpha = built["plugins"]["alpha"]
    assert [each["version"] for each in alpha["versions"]] == ["1.0"]
    assert (alpha["category"], alpha["tags"]) == ("games", ["cards"])  # the newest release's plugin.toml says
    assert alpha["versions"][0]["locks"] == [{"python": "3.12", "platform": "any", "dependencies": []},
                                             {"python": "3.13", "platform": "any", "dependencies": []}]
    text = "\n".join(report)
    assert "alpha 1.2: waits for review" in text
    assert "alpha 1.1: left out: it requires Navigator itself" in text
    assert "beta 1.0: left out: its plugin.toml's id is gamma" in text
    assert "no lock for Python 3.14" in text
    # What the client reads, and installs from.
    read = index.parse(json.loads(json.dumps(built)))
    assert index.install(read, "alpha", have={}).record.version == "1.0"
    # Built again from the first: nothing fetched for what it had.
    again = FakeSources(sources.found)
    rebuilt = build.build(entries, sources=again, locker=FakeLocker(), previous=built, platforms=["linux_x86_64"])
    assert rebuilt["plugins"]["alpha"]["versions"] == alpha["versions"]
    assert good.as_uri() not in again.fetched and rebuilt["plugins"]["alpha"]["name"] == "alpha"
    assert (rebuilt["plugins"]["alpha"]["category"], rebuilt["plugins"]["alpha"]["tags"]) == ("games", ["cards"])


def test_locks_collapse_to_any_only_when_every_machine_has_the_same_pure_wheels():
    collapse = builder().collapse
    pure = [{"name": "a", "version": "1", "url": "https://x/a-1-py3-none-any.whl", "sha256": "s"}]
    compiled = [{"name": "b", "version": "1", "url": "https://x/b-1-cp312-cp312-manylinux_x86_64.whl", "sha256": "s"}]
    same = [{"python": "3.12", "platform": "linux_x86_64", "dependencies": pure},
            {"python": "3.12", "platform": "linux_aarch64", "dependencies": pure}]
    assert collapse(same) == [{"python": "3.12", "platform": "any", "dependencies": pure}]
    differ = [{"python": "3.12", "platform": "linux_x86_64", "dependencies": compiled},
              {"python": "3.12", "platform": "linux_aarch64", "dependencies": pure}]
    assert collapse(differ) == differ


def test_the_index_is_navigatorfm_orgs_and_signed_with_the_release_key():
    """The index is published beside the website (plugin-index.yml), and Navigator
    checks it against the key the apt and dnf repositories are signed with."""
    assert index.DEFAULT_INDEXES[0] == "https://navigatorfm.org/plugins/index.json"
    shipped = SHIPPED_KEY()
    assert shipped is not None
    keyring = ROOT / "packaging" / "linux" / "repo" / "navigator-fm-archive-keyring.asc"
    assert shipped.read_bytes() == keyring.read_bytes(), \
        "navigator/assets/plugin-index-key.asc must be a copy of the archive keyring: rotate both"


def test_a_wheels_address_relative_to_the_index_is_resolved_against_where_it_was_read(tmp_path):
    """The wheels the index's own workflow builds are named ``wheels/...``: the
    index works on navigatorfm.org, GitHub Pages or a mirror on disk alike."""
    entry_data = {"schema": 1, "plugins": {"alpha": entry({"version": "1.0", "api": 1, "navigator": "",
                                                            "wheel": {"url": "wheels/a-1.0-py3-none-any.whl",
                                                                      "sha256": "0" * 64}, "locks": []})}}
    read = index.parse(entry_data, "https://yogsagot.github.io/navigator/plugins/index.json")
    assert read.plugins["alpha"].releases[0].url == \
        "https://yogsagot.github.io/navigator/plugins/wheels/a-1.0-py3-none-any.whl"
    path = tmp_path / "plugins" / "index.json"
    path.parent.mkdir()
    path.write_text(json.dumps(entry_data))
    assert index.load(path).plugins["alpha"].releases[0].url == (tmp_path / "plugins" / "wheels").as_uri() + \
        "/a-1.0-py3-none-any.whl"



# -- the catalogue window installing ------------------------------------------------------------------


def test_the_catalogue_installs_and_updates_all_and_stays_open(tmp_path):
    from navigator.__main__ import Navigator
    from navigator.widgets.setup.plugin_catalogue_dialog import PluginCatalogueDialog
    from tests.conftest import FakeTerminal, Until, run_app

    old = {pid: plugin_wheel(tmp_path / f"old_{pid}", pid, "1.0") for pid in ("alpha", "beta")}
    new = {pid: plugin_wheel(tmp_path / f"new_{pid}", pid, "1.1") for pid in ("alpha", "beta", "gamma")}
    for pid, wheel in old.items():
        store.install_wheels(wheel, have={})
    found = index.parse({"schema": 1, "plugins": {
        pid: entry(release(new[pid], "1.1"), name=pid.title()) for pid in ("alpha", "beta", "gamma")}})
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(120, 40))
    seen = {}

    def show(a):
        seen["answer"] = a.spawn(PluginCatalogueDialog(found, {"alpha": "1.0", "beta": "1.0"}).execute(a))

    def install_gamma(a):
        dialog = seen["dialog"] = a.modal
        seen["update_all_before"] = dialog.update_all_button.disabled
        dialog.entries.cursor = [e.id for e in dialog.shown].index("gamma")
        a.spawn(dialog.install_current())

    def after_one(a):
        dialog = a.modal
        seen["still_open"] = dialog is seen["dialog"]
        seen["gamma"] = (dialog.entries.status(found.plugins["gamma"]), dialog.pick.text, dialog.pick.disabled)
        a.spawn(dialog.update_all())

    def after_all(a):
        dialog = seen["dialog"]
        seen["statuses"] = {e.id: dialog.entries.status(e) for e in dialog.shown}
        seen["update_all_after"] = dialog.update_all_button.disabled
        seen["counts"] = dialog.counts.text
        dialog.close(dialog.installed or None)

    run_app(app, [show, Until(lambda a: isinstance(a.modal, PluginCatalogueDialog)), install_gamma,
                  Until(lambda a: store.find("gamma") is not None and a.modal is seen["dialog"]
                        and a.modal.have.get("gamma") == "1.1"), after_one,
                  Until(lambda a: seen["dialog"].have == {"alpha": "1.1", "beta": "1.1", "gamma": "1.1"}
                        and a.modal is seen["dialog"], timeout=10), after_all], timeout=60)
    assert seen["update_all_before"] is False  # alpha and beta have one
    assert seen["still_open"] and seen["gamma"] == ("installed", "Installed", True)
    assert seen["statuses"] == {"alpha": "installed", "beta": "installed", "gamma": "installed"}
    assert seen["update_all_after"] is True and seen["counts"] == "3 plugins, 3 installed"
    assert {pid: store.find(pid).version for pid in ("alpha", "beta", "gamma")} == {
        "alpha": "1.1", "beta": "1.1", "gamma": "1.1"}
    assert [record.id for record in seen["answer"].result()] == ["gamma", "alpha", "beta"]


def test_cancel_stops_update_all_once_the_plugin_being_installed_is_done(tmp_path, monkeypatch):
    import threading

    from navigator.__main__ import Navigator
    from navigator.widgets.file_ops.write_win import WriteWin
    from navigator.widgets.setup.plugin_catalogue_dialog import PluginCatalogueDialog
    from tests.conftest import FakeTerminal, Until, run_app

    for pid in ("alpha", "beta"):
        store.install_wheels(plugin_wheel(tmp_path / f"old_{pid}", pid, "1.0"), have={})
    new = {pid: plugin_wheel(tmp_path / f"new_{pid}", pid, "1.1") for pid in ("alpha", "beta")}
    found = index.parse({"schema": 1, "plugins": {pid: entry(release(new[pid], "1.1"), name=pid.title())
                                                  for pid in ("alpha", "beta")}})
    first, go_on = threading.Event(), threading.Event()
    real = index.install

    def slow(*args, **kwargs):  # the first install waits until the box has been cancelled
        first.set()
        go_on.wait(5)
        return real(*args, **kwargs)

    monkeypatch.setattr(index, "install", slow)
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(120, 40))
    seen = {}

    def start(a):
        dialog = seen["dialog"] = a.modal
        a.spawn(dialog.update_all())

    def cancel(a):
        seen["notice"] = a.modal.notice
        a.modal.close(None)  # Cancel
        go_on.set()

    run_app(app, [lambda a: a.spawn(PluginCatalogueDialog(found, {"alpha": "1.0", "beta": "1.0"}).execute(a)),
                  Until(lambda a: isinstance(a.modal, PluginCatalogueDialog)), start,
                  Until(lambda a: first.is_set() and isinstance(a.modal, WriteWin)), cancel,
                  Until(lambda a: a.modal is seen["dialog"] and seen["dialog"].installed)], timeout=30)
    assert seen["notice"] == "Updating Alpha (1 of 2)"
    assert [record.id for record in seen["dialog"].installed] == ["alpha"]  # beta never started
    assert (store.find("alpha").version, store.find("beta").version) == ("1.1", "1.0")


def test_a_double_click_on_a_plugin_installs_it_once(tmp_path, monkeypatch):
    from navigator.__main__ import Navigator
    from navigator.widgets.setup.plugin_catalogue_dialog import PluginCatalogueDialog
    from tests.conftest import FakeTerminal, Until, run_app

    wheel = plugin_wheel(tmp_path / "gamma", "gamma", "1.0")
    found = index.parse({"schema": 1, "plugins": {"gamma": entry(release(wheel, "1.0"), name="Gamma")}})
    calls = []
    real = index.install
    monkeypatch.setattr(index, "install", lambda *a, **k: (calls.append(a[1]), real(*a, **k))[1])
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(120, 40))
    seen = {}

    def double_click_twice(a):
        dialog = seen["dialog"] = a.modal
        dialog.entries.cursor = 0
        # What a double click on the row does (ListViewer.on_double_click), twice before the first is done.
        a.spawn(dialog.entries.choose())
        a.spawn(dialog.entries.choose())

    run_app(app, [lambda a: a.spawn(PluginCatalogueDialog(found, {}).execute(a)),
                  Until(lambda a: isinstance(a.modal, PluginCatalogueDialog)), double_click_twice,
                  Until(lambda a: a.modal is seen["dialog"] and seen["dialog"].installed)], timeout=30)
    assert calls == ["gamma"] and store.find("gamma").version == "1.0"
    assert seen["dialog"].entries.status(found.plugins["gamma"]) == "installed"
