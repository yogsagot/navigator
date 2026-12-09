"""``nav plugin new`` and ``nav plugin check``: starting a plugin, and finding
what would keep it out of Navigator or the plugin index before anyone else does.

``new ID`` writes a project that builds, loads and passes its own test as it
stands: ``pyproject.toml`` with the entry point, the package with its
``plugin.toml``, a ``Plugin`` with a settings section and a command in
Utilities, one ``.nml`` dialog (built, its generated halves beside it, as a
plugin ships them), ``docs/en/README.md`` for F1, an empty ``locales/`` and a
test using :mod:`navigator.testing`.

``check PATH`` (a project or its package) says, each as a line, what is wrong
-- an error stops it loading or being listed -- and what is only a warning:

* the manifest: readable, its id, its ``entry`` in the package, this
  Navigator's API and version;
* ``pyproject.toml``: the entry point under the id, ``plugin.toml`` shipped;
* the markup: every ``.nml``'s generated halves there and current
  (``navml build --check``);
* the catalogues: each ``locales/CODE.toml`` against the captions the code
  uses (``navml.translate.scan``);
* the plugin loaded by Navigator's own loader: imported, its class made,
  what its package holds registered (models' tables named ``plugin_<id>_``),
  its ``register()`` run -- then taken away again.
"""

from __future__ import annotations

import asyncio
import re
import subprocess
import sys
import textwrap
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

from navigator.lib.plugins import manifest as manifests
from navigator.lib.plugins.manifest import CATEGORIES

__all__ = ["Report", "check", "new"]


# -- new -----------------------------------------------------------------------------------------------


def _class_name(plugin_id: str) -> str:
    return plugin_id[:1].upper() + plugin_id[1:]


def files_for(plugin_id: str, name: str) -> dict[str, str]:
    """The skeleton's files, by path relative to the project."""
    package = f"navigator_plugin_{plugin_id}"
    cls = _class_name(plugin_id)
    categories = ", ".join(CATEGORIES)
    files = {
        "pyproject.toml": f'''\
            # `python -m build` makes the wheel; `nav plugin check .` first.
            [build-system]
            requires = ["setuptools>=77"]
            build-backend = "setuptools.build_meta"

            [project]
            name = "navigator-plugin-{plugin_id}"
            version = "0.1.0"
            description = "{name}: a Navigator plugin"
            requires-python = ">=3.12"
            # Never navigator-fm: a plugin runs inside Navigator.
            dependencies = []

            # How Navigator finds it when it is pip-installed beside Navigator.
            [project.entry-points."navigator.plugins"]
            {plugin_id} = "{package}:{cls}Plugin"

            [tool.setuptools.packages.find]
            include = ["{package}*"]

            # What is not Python: the manifest, the markup's halves, catalogues, help, styles, .ini layers.
            [tool.setuptools.package-data]
            "*" = ["plugin.toml", "*.nml", "*.pyi", "locales/*.toml", "docs/**/*.md", "styles/*.nss", "layers/*.ini"]
            ''',
        "README.md": f'''\
            # {name}

            A [Navigator](https://navigatorfm.org/) plugin.

            - `nav --plugin-dev .` runs Navigator with it loaded from here.
            - `nav plugin check .` says what would keep it out of Navigator or the plugin index.
            - `python -m navml build {package}` after changing a `.nml`.
            - `python -m pytest` runs its tests.
            - `python -m build` makes the wheel to publish.
            ''',
        f"{package}/plugin.toml": f'''\
            # What the plugin is; Navigator reads it without importing the code.
            id = "{plugin_id}"
            name = "{name}"
            version = "0.1.0"
            api = 1
            entry = "{package}:{cls}Plugin"
            description = "{name}: a Navigator plugin"
            homepage = ""
            license = ""
            # Where the catalogue lists it: {categories}.
            category = "other"
            # Words the catalogue's Find matches: lower case, at most 8.
            tags = []

            # What "remove with its data" deletes.
            [data]
            settings = true
            tables = true
            keybindings = true
            ''',
        f"{package}/__init__.py": f'''\
            """{name}: a Navigator plugin.  PLUGINS.md in Navigator's repository is the guide."""

            from __future__ import annotations

            from typing import Any, cast

            from navkit.commands import Command
            from navkit.i18n import tr

            from navigator.plugin import Plugin
            from navigator.settings import SETTINGS, Section, Setting


            class {cls}Data(Section):
                """``[plugin_{plugin_id}]`` in ``navigator.ini``."""

                name = "plugin_{plugin_id}"
                title = "{name}"

                greeting: str = Setting("Hello from a plugin", doc="What the {name} box says")


            def settings() -> {cls}Data:
                return cast({cls}Data, getattr(SETTINGS, {cls}Data.name))


            class Show{cls}(Command):
                """Utilities > {name}: its title is what the command palette lists."""

                title = "{name}"


            async def show(app: Any, command: Show{cls}) -> None:
                """A handler starts a dialog; it never waits for one."""
                from {package}.hello_dialog import HelloDialog

                app.shell.spawn(HelloDialog(prompt=settings().greeting).execute(app))


            class {cls}Plugin(Plugin):
                """What ``plugin.toml``'s entry names.  ``sections`` are registered before ``register()``."""

                sections = ({cls}Data,)

                def register(self) -> None:
                    self.host.register_command(Show{cls}, show)

                async def start(self, app: Any) -> None:
                    # Its own captions go through tr(), translated by its catalogues.
                    self.host.add_menu_item(app.shell.menu.utilities, tr("{name}..."), Show{cls})
            ''',
        f"{package}/hello_dialog/__init__.py": f'''\
            """The plugin's box."""

            from {package}.hello_dialog.hello_dialog import HelloDialog

            __all__ = ["HelloDialog"]
            ''',
        f"{package}/hello_dialog/hello_dialog.nml": f'''\
            from navml.widgets.dialog.dialog import Dialog

            #: A navml component: this markup, the hand-written half beside it, and
            #: the halves `python -m navml build {package}` generates, shipped with it.
            HelloDialog(Dialog):
                modal_width: 44
                modal_height: 8
                title: "{name}"
                buttons: "ok"
            ''',
        f"{package}/hello_dialog/hello_dialog.py": '''\
            """What the box does beyond its markup: nothing yet."""

            from __future__ import annotations

            from navml.widgets.dialog.dialog import Dialog


            class HelloDialog(Dialog):
                """The greeting, and OK."""
            ''',
        f"{package}/locales/__init__.py": '''\
            """The plugin's catalogues: `python -m navml extract CODE PACKAGE` writes CODE.toml here."""
            ''',
        f"{package}/docs/en/README.md": f'''\
            # {name}

            What the plugin does, for the user: F1's contents page lists this page under *Plugins*.
            ''',
        "tests/test_plugin.py": f'''\
            """The plugin loaded by Navigator's own loader, in a sandbox."""

            from pathlib import Path

            from navigator.testing import Sandbox, Until, plugin_app, run_app

            PACKAGE = Path(__file__).resolve().parent.parent / "{package}"


            def test_it_starts_and_adds_its_menu_item(tmp_path):
                with Sandbox(tmp_path):
                    app = plugin_app(PACKAGE)
                    seen = []

                    def look(a):
                        # Searched through submenus: a plugin's item is in Utilities > Plugins, not on Utilities.
                        command = a.plugins.get("{plugin_id}").module.Show{cls}
                        item = a.shell.menu.utilities.item_for(command)
                        seen.append(item.text if item is not None else None)

                    run_app(app, [Until(lambda a: a.plugins.get("{plugin_id}").state == "started"), look])
                    assert seen == ["{name}..."]
                    assert app.plugins.get("{plugin_id}").state == "stopped"
            ''',
    }
    return {path: textwrap.dedent(text) for path, text in files.items()}


def new(plugin_id: str, where: Path, *, name: str = "") -> Path:
    """The skeleton of plugin *plugin_id* in *where* (which must not exist),
    its markup built.  ``ValueError`` for an id that is not one or a place
    that is taken."""
    if not manifests.ID.match(plugin_id):
        raise ValueError(f"{plugin_id!r} is not an id: lower-case letters and digits, a letter first")
    if where.exists():
        raise ValueError(f"{where} is there already")
    for path, text in files_for(plugin_id, name or _class_name(plugin_id)).items():
        target = where / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    done = _navml(["build", f"navigator_plugin_{plugin_id}"], where)
    if done.returncode != 0:
        raise ValueError("navml build failed: " + (done.stdout + done.stderr).strip())
    return where


def _navml(arguments: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    """``python -m navml ARGUMENTS`` in *cwd*, the package importable from there."""
    import os

    return subprocess.run([sys.executable, "-m", "navml", *arguments], cwd=cwd, capture_output=True, text=True,
                          env={**os.environ, "PYTHONPATH": os.pathsep.join([str(cwd), *sys.path])})


# -- check ---------------------------------------------------------------------------------------------


@dataclass
class Report:
    """What :func:`check` found: the errors, the warnings and the checks passed, each a line."""

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    passed: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        """Whether the check found no error."""
        return not self.errors


def _package_of(path: Path) -> Path:
    """*path*'s plugin package: itself, or the one directory in it with a ``plugin.toml``."""
    path = path.resolve()
    if (path / manifests.FILE).is_file():
        return path
    found = [each for each in sorted(path.iterdir()) if (each / manifests.FILE).is_file()] if path.is_dir() else []
    if len(found) != 1:
        raise ValueError(f"{path} holds {'no' if not found else 'more than one'} plugin package "
                         f"(a directory with a {manifests.FILE})")
    return found[0]


def check(path: Path, *, load: bool = True) -> Report:
    """What :mod:`this module`'s docstring lists, for the project or package at *path*."""
    report = Report()
    try:
        package = _package_of(path)
    except ValueError as error:
        report.errors.append(str(error))
        return report
    project = package.parent
    # The manifest.
    try:
        manifest = manifests.read(package / manifests.FILE)
    except manifests.ManifestError as error:
        report.errors.append(str(error))
        return report
    if manifest.package != package.name:
        report.errors.append(f"plugin.toml: entry {manifest.entry} is not in {package.name}/")
    why = manifests.compatible(manifest)
    if why:
        report.errors.append(f"plugin.toml: {why}")
    else:
        report.passed.append(f"plugin.toml: {manifest.id} {manifest.version}, API {manifest.api}")
    if not package.name.startswith("navigator_plugin_"):
        report.warnings.append(f"the package is {package.name}; navigator_plugin_{manifest.id} keeps it clear of "
                               "every other module")
    if not manifest.license:
        report.warnings.append("plugin.toml: no license; the plugin index lists it")
    if not manifest.category:
        report.warnings.append(f"plugin.toml: no category; the catalogue lists it under none ({', '.join(CATEGORIES)})")
    if not manifest.tags:
        report.warnings.append("plugin.toml: no tags; the catalogue's Find matches only its id, name and description")
    # The project.
    _pyproject(project / "pyproject.toml", manifest, report)
    # The markup.
    if any(package.rglob("*.nml")):
        done = _navml(["build", "--check", package.name], project)
        if done.returncode == 0:
            report.passed.append("markup: every generated half current")
        else:
            said = (done.stdout + done.stderr).strip().splitlines()
            report.errors.append("markup: " + (said[-1] if said else "navml build --check failed")
                                 + f" -- python -m navml build {package.name}")
    # The catalogues.
    _catalogues(package, report)
    # Loaded as Navigator loads it.
    if load and not report.errors:
        _load(package, manifest, report)
    return report


def _pyproject(path: Path, manifest: manifests.Manifest, report: Report) -> None:
    if not path.is_file():
        report.warnings.append("no pyproject.toml beside the package: nothing builds its wheel")
        return
    try:
        project = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as error:
        report.errors.append(f"pyproject.toml: {error}")
        return
    before = len(report.errors)
    points = project.get("project", {}).get("entry-points", {}).get("navigator.plugins", {})
    if manifest.id not in points:
        report.errors.append(f'pyproject.toml: no entry point {manifest.id} in [project.entry-points."navigator.plugins"]')
    elif points[manifest.id].partition(":")[0].split(".")[0] != manifest.package:
        report.errors.append(f"pyproject.toml: the entry point names {points[manifest.id]}, not the package "
                             f"{manifest.package}")
    requires = " ".join(project.get("project", {}).get("dependencies", []))
    if re.search(r"\bnavigator[-_.]fm\b|\bnavfm\b", requires):
        report.errors.append("pyproject.toml: it depends on navigator-fm; a plugin runs inside Navigator and must not")
    data = project.get("tool", {}).get("setuptools", {}).get("package-data", {})
    shipped = [pattern for patterns in data.values() for pattern in patterns]
    if not any(pattern in ("plugin.toml", "*.toml") for pattern in shipped):
        report.errors.append("pyproject.toml: plugin.toml is not in [tool.setuptools.package-data]; the wheel "
                             "would leave it out")
    if len(report.errors) == before:
        report.passed.append("pyproject.toml: the entry point, plugin.toml shipped")


def _catalogues(package: Path, report: Report) -> None:
    from navml import translate

    catalogues = sorted((package / "locales").glob("*.toml")) if (package / "locales").is_dir() else []
    if not catalogues:
        report.warnings.append("no catalogue in locales/: the plugin speaks English in every language "
                               f"(python -m navml extract CODE {package.name})")
        return
    keys = translate.scan(package).keys
    for path in catalogues:
        strings = translate.read(path).get("strings", {})
        missing = [key for key in keys if not strings.get(key)]
        if missing:
            report.warnings.append(f"locales/{path.name}: {len(missing)} of {len(keys)} untranslated, "
                                   f"first {missing[0]!r} (python -m navml extract {path.stem} {package.name})")
        else:
            report.passed.append(f"locales/{path.name}: every caption translated")


def _load(package: Path, manifest: manifests.Manifest, report: Report) -> None:
    from navigator.lib.appearance import scheme
    from navigator.lib.plugins import Plugins

    before = set(scheme.PLUGIN_SHEETS)
    found = Plugins.discover(folder=package.parent, entry_points=[])
    found.items = [record for record in found.items if record.source == str(package)]
    found.register()
    record = found.items[0] if found.items else None
    if record is None or record.state != "registered":
        report.errors.append(f"loading: {record.error if record is not None else 'not found'}")
    else:
        report.passed.append("loading: imported, registered and taken away again")
        _stylesheets([name for name in scheme.PLUGIN_SHEETS if name not in before], report)
    asyncio.run(found.stop(None))


def _stylesheets(names: list[str], report: Report) -> None:
    """The sheets the plugin registered, each parsed after the default theme's, as Navigator reads them --
    with the plugin's widgets imported, so a property is checked against what they declare.  One that will
    not parse is left out at the start (and logged), so the plugin's windows would come up unstyled."""
    from navkit.stylesheet import StylesheetError, load
    from navigator.lib.appearance import scheme

    scheme._import_widgets()
    base = [scheme._source(item) for item in (scheme.SCHEME_PATH, scheme.ATTRIBUTES_PATH,
                                              scheme.theme_path(scheme.DEFAULT_THEME))]
    for name in names:
        source = scheme.PLUGIN_SHEETS[name]
        try:
            text = source.read_text(encoding="utf-8") if isinstance(source, Path) else source
            load([*base, (name, text)])
        except OSError as error:
            report.errors.append(f"stylesheet {name}: {error}")
        except StylesheetError as error:
            report.errors.append(f"stylesheet: {error}")
        else:
            report.passed.append(f"stylesheet {name}: read with the default theme")
