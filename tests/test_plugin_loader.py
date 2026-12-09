"""The plugin package: ``plugin.toml``, the ``Plugin`` base class, and the
loader that reads one and makes the other -- what an author writes."""

from __future__ import annotations

import asyncio
import sys
import textwrap
from pathlib import Path

import pytest

from navigator.lib.plugins import Plugins
from navigator.lib.plugins.manifest import ManifestError, compatible, matches, parse
from navigator.plugin import API_VERSION, Plugin


@pytest.fixture
def folder(tmp_path):
    place = tmp_path / "plugins"
    place.mkdir()
    return place


MANIFEST = """\
id = "{id}"
name = "A test plugin"
version = "1.0"
api = {api}
entry = "{package}:{cls}"
{extra}
"""


def package(folder: Path, name: str, source: str, *, id: str = "", api: int = API_VERSION, cls: str = "Thing",
            extra: str = "") -> Path:
    place = folder / name
    place.mkdir()
    (place / "__init__.py").write_text(textwrap.dedent(source))
    (place / "plugin.toml").write_text(MANIFEST.format(id=id or name, api=api, package=name, cls=cls, extra=extra))
    return place


# -- the manifest ------------------------------------------------------------------------------------


def test_a_manifest_reads_and_checks_what_it_must_have():
    manifest = parse('id = "git"\nname = "Git"\nversion = "1.2"\napi = 1\nentry = "pkg.mod:Cls"\n'
                     'navigator = ">=0.0.1, <9"\nfuture_key = "ignored"\n[data]\ntables = false\n')
    assert (manifest.id, manifest.module, manifest.package) == ("git", "pkg.mod", "pkg")
    assert manifest.data.tables is False and manifest.data.settings is True
    for text, why in (('name = "x"', "id is missing"),
                      ('id = "Git"\nname = "x"\nversion = "1"\napi = 1\nentry = "a:B"', "is not lower-case"),
                      ('id = "my_tool"\nname = "x"\nversion = "1"\napi = 1\nentry = "a:B"', "is not lower-case"),
                      ('id = "g"\nname = "x"\nversion = "1"\napi = "1"\nentry = "a:B"', "api"),
                      ('id = "g"\nname = "x"\nversion = "1"\napi = 1\nentry = "a.B"', "package.module:Class"),
                      ('id = "g"\nname = "x"\nversion = "1"\napi = 1\nentry = "a:B"\nnavigator = "~=1"', "range"),
                      ("id = [", None)):
        with pytest.raises(ManifestError, match=why):
            parse(text)


def test_a_manifests_category_and_tags_are_read_and_checked():
    head = 'id = "g"\nname = "G"\nversion = "1"\napi = 1\nentry = "a:B"\n'
    manifest = parse(head + 'category = "development"\ntags = ["git", "c++", "k8s", "git"]\n')
    assert manifest.category == "development" and manifest.tags == ("git", "c++", "k8s")  # once each
    assert (parse(head).category, parse(head).tags) == ("", ())  # both optional
    for text, why in (('category = "tools"', "is not one of"), ('tags = "git"', "not a list"),
                      ('tags = ["Git"]', "is not lower-case"), ('tags = ["two words"]', "is not lower-case"),
                      ("tags = [" + ", ".join(f'"t{n}"' for n in range(9)) + "]", "at most 8")):
        with pytest.raises(ManifestError, match=why):
            parse(head + text)


@pytest.mark.parametrize("spec, version, expected", [
    ("", "0.0.5", True), (">=0.3, <0.5", "0.4.2", True), (">=0.3, <0.5", "0.5", False),
    (">=0.3", "0.3.0", True), ("==0.4.*", "0.4.9", True), ("==0.4.*", "0.40", False),
    ("!=0.4.*", "0.5", True), ("<1", "0.9.9rc1", True), ("==1.0", "1", True), (">0.2", "0.2.0", False),
])
def test_version_ranges(spec, version, expected):
    assert matches(spec, version) is expected


def test_compatible_names_why_not():
    manifest = parse('id = "g"\nname = "G"\nversion = "1"\napi = 7\nentry = "a:B"\nnavigator = "<0.1"\n')
    assert "plugin API 7" in compatible(manifest, "0.0.5")
    assert compatible(manifest, "0.0.5", apis={7}) == ""
    assert "made for Navigator <0.1" in compatible(manifest, "0.2", apis={7})


# -- the loader --------------------------------------------------------------------------------------


def test_the_loader_makes_the_class_and_runs_its_three_steps(folder):
    package(folder, "navigator_plugin_life", """
        from navigator.plugin import Plugin

        steps = []

        class Thing(Plugin):
            def register(self):
                steps.append(("register", self.id, self.host.name, self.version))

            async def start(self, app):
                steps.append("start")

            def stop(self, app):          # a plain def is fine too
                steps.append("stop")
        """, id="life")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    record = found.get("life")
    assert record.state == "registered", record.error
    assert isinstance(record.instance, Plugin)
    asyncio.run(found.start(object()))
    asyncio.run(found.stop(object()))
    assert record.module.steps == [("register", "life", "life", "1.0"), "start", "stop"]


def test_a_disabled_or_incompatible_plugin_is_listed_and_never_imported(folder):
    package(folder, "navigator_plugin_off", "raise RuntimeError('imported')", id="off")
    package(folder, "navigator_plugin_old", "raise RuntimeError('imported')", id="old", api=99)
    package(folder, "navigator_plugin_far", "raise RuntimeError('imported')", id="far",
            extra='navigator = ">=999"')
    found = Plugins.discover(folder=folder, disabled=("off",), entry_points=[])
    found.register()
    assert found.get("off").state == "disabled"
    assert found.get("old").state == "incompatible" and "plugin API 99" in found.get("old").error
    assert found.get("far").state == "incompatible" and ">=999" in found.get("far").error
    assert not any(name.startswith(("navigator_plugin_off", "navigator_plugin_old", "navigator_plugin_far"))
                   for name in sys.modules)


def test_an_entry_that_is_not_a_plugin_class_fails_and_a_package_without_a_manifest_is_said(folder):
    package(folder, "navigator_plugin_bare", "Thing = object", id="bare")
    (folder / "oldstyle.py").write_text("def register(host): pass\n")
    (folder / "notes").mkdir()
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    assert found.get("bare").state == "failed" and "Plugin subclass" in found.get("bare").error
    assert any("oldstyle.py has no plugin.toml" in problem for problem in found.problems)
    assert found.names == ["bare"]


def test_the_entry_must_be_in_the_directory_it_is_found_in(folder):
    place = package(folder, "navigator_plugin_here", "", id="here")
    (place / "plugin.toml").write_text(MANIFEST.format(id="here", api=1, package="elsewhere", cls="X", extra=""))
    found = Plugins.discover(folder=folder, entry_points=[])
    assert found.get("here").state == "failed" and "not in navigator_plugin_here/" in found.get("here").error


def test_the_first_source_of_an_id_wins(folder, tmp_path):
    other = tmp_path / "dev"
    other.mkdir()
    package(folder, "navigator_plugin_a", "", id="same")
    package(other, "navigator_plugin_b", "", id="same")
    found = Plugins.discover(folder=folder, folders=[other], entry_points=[])
    assert len(found) == 1 and found.get("same").source.endswith("navigator_plugin_a")
    assert any("navigator_plugin_b is left out" in problem for problem in found.problems)


def test_an_entry_point_is_found_by_its_packages_manifest_without_importing_it(tmp_path, monkeypatch):
    site = tmp_path / "site"
    site.mkdir()
    package(site, "navigator_plugin_pip", "raise RuntimeError('imported')", id="pip")
    monkeypatch.syspath_prepend(str(site))

    class Point:
        name = "pip"
        value = "navigator_plugin_pip:Thing"

    found = Plugins.discover(folder=tmp_path / "none", entry_points=[Point()], disabled=("pip",))
    assert found.get("pip").state == "disabled" and found.get("pip").manifest.version == "1.0"
    assert "navigator_plugin_pip" not in sys.modules

    class Misnamed(Point):
        name = "other"

    found = Plugins.discover(folder=tmp_path / "none", entry_points=[Misnamed()])
    assert found.get("pip").state == "failed" and "the manifest's id is pip" in found.get("pip").error


def test_the_package_s_assets_are_registered_before_register(folder):
    from navigator.lib.appearance import scheme
    from navigator.lib.config import associations
    from navigator.lib.help import pages
    from navigator.settings import SETTINGS

    place = package(folder, "navigator_plugin_assets", """
        from navigator.plugin import Plugin
        from navigator.settings import Section, Setting

        class AssetsData(Section):
            name = "plugin_assets"
            title = "Assets"
            colour: str = Setting("blue", doc="A colour")

        seen = []

        class Thing(Plugin):
            sections = (AssetsData,)

            def register(self):
                seen.append(self.settings.colour)
        """, id="assets")
    (place / "docs" / "en").mkdir(parents=True)
    (place / "docs" / "en" / "README.md").write_text("# Assets\n")
    (place / "styles").mkdir()
    (place / "styles" / "panel.nss").write_text("")
    (place / "layers").mkdir()
    (place / "layers" / "highlight.ini").write_text("[*.asset]\nlexer = python\n")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    record = found.get("assets")
    assert record.state == "registered", record.error
    assert record.module.seen == ["blue"] and SETTINGS.plugin_assets.colour == "blue"
    assert "plugin_assets" in pages.ROOTS
    assert "plugin_assets_panel" in scheme.PLUGIN_SHEETS
    assert associations.layer_texts("highlight.ini")
    asyncio.run(found.stop(object()))
    assert "plugin_assets" not in pages.ROOTS and "plugin_assets_panel" not in scheme.PLUGIN_SHEETS


def test_a_model_outside_the_plugins_tables_is_refused(folder):
    package(folder, "navigator_plugin_db", """
        from navkit.database import Model
        from navigator.plugin import Plugin

        class Mine(Model):
            __table__ = "plugin_db_rows"

        class Theirs(Model):
            __table__ = "bookmarks"

        class Thing(Plugin):
            models = (Mine,)

        class Greedy(Plugin):
            models = (Mine, Theirs)
        """, id="db")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    assert found.get("db").state == "registered", found.get("db").error
    (folder / "navigator_plugin_db" / "plugin.toml").write_text(
        MANIFEST.format(id="db", api=1, package="navigator_plugin_db", cls="Greedy", extra=""))
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    assert found.get("db").state == "failed" and "plugin_db_" in found.get("db").error


def test_data_and_cache_directories_are_the_plugins_own(folder, tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    package(folder, "navigator_plugin_dirs", "from navigator.plugin import Plugin\nclass Thing(Plugin): pass\n",
            id="dirs")
    found = Plugins.discover(folder=folder, entry_points=[])
    found.register()
    plugin = found.get("dirs").instance
    assert plugin.data_dir == tmp_path / "data" / "navigator" / "plugin-data" / "dirs" and plugin.data_dir.is_dir()
    assert plugin.cache_dir == tmp_path / "cache" / "navigator" / "plugin-cache" / "dirs"
    with pytest.raises(AttributeError, match="no settings section"):
        plugin.settings


def test_plugin_dev_adds_a_directory_for_the_session(folder, tmp_path, monkeypatch):
    import navigator.lib.plugins as plugins_module
    from navigator.__main__ import load_plugins

    dev = tmp_path / "dev"
    dev.mkdir()
    package(dev, "navigator_plugin_dev", "from navigator.plugin import Plugin\nclass Thing(Plugin): pass\n",
            id="dev")
    monkeypatch.setattr(plugins_module, "directory", lambda: folder)
    monkeypatch.setattr(plugins_module, "installed", lambda cache=None: [])
    assert load_plugins(dev_folders=[dev]).get("dev").state == "registered"
    assert load_plugins().get("dev") is None
