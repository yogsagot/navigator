"""``plugin.toml``: what a plugin is, read without importing its code.

Every plugin package has one at its root, beside its ``__init__.py``::

    id = "git"                        # [a-z][a-z0-9]*: owns plugin_git, plugin_git_*
    name = "Git status"
    version = "1.2.0"
    api = 1                           # navigator.plugin.API_VERSION it was written for
    navigator = ">=0.3, <0.5"         # the Navigator versions it was tested with
    entry = "navigator_plugin_git:GitPlugin"
    description = "..."
    homepage = "https://..."
    license = "MIT"
    category = "development"          # one of CATEGORIES: where the catalogue lists it
    tags = ["git", "vcs", "commit"]   # words the catalogue's Find matches (lower case, at most 8)

    [data]                            # what removing it with its data deletes
    settings = true                   # [plugin_git*] in navigator.ini
    tables = true                     # plugin_git_* in navigator.db
    keybindings = true                # [plugin_git*] in keybindings.ini

Reading it is all the loader needs to list a plugin, leave out a disabled one
and refuse one written for another Navigator -- so a plugin that is off never
runs a line of its own.  Unknown keys are left alone: a newer manifest still
reads.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from navkit.i18n import tr_noop

__all__ = ["CATEGORIES", "FILE", "DataPolicy", "Manifest", "ManifestError", "category_caption", "compatible",
           "kind_line", "matches", "parse", "read",
           "PLATFORMS", "runs_here", "this_platform"]

#: The manifest's name, at the root of the plugin's package.
FILE = "plugin.toml"

#: The systems ``platforms`` may name: ``sys.platform``'s words for them.
PLATFORMS = ("linux", "darwin")

#: What an id may be: lower-case letters and digits, a letter first.  No
#: ``_``: a plugin owns ``plugin_<id>`` and ``plugin_<id>_<name>``, and with
#: one, ``pro`` would own what ``pro_x`` names -- its sections, its tables,
#: which removing ``pro`` with its data would delete.
ID = re.compile(r"[a-z][a-z0-9]*\Z")
#: An ``entry``: ``package.module:Class``.
ENTRY = re.compile(r"[A-Za-z_]\w*(\.[A-Za-z_]\w*)*:[A-Za-z_]\w*(\.[A-Za-z_]\w*)*\Z")
#: The categories a plugin may name, in the order the catalogue lists them, with their captions (English; shown
#: through ``tr``).  A fixed list, so the catalogue groups and filters by it and every language names them.
CATEGORIES: dict[str, str] = {
    "files": tr_noop("Files and drives"),
    "viewers": tr_noop("Viewers and documents"),
    "development": tr_noop("Development"),
    "system": tr_noop("System"),
    "multimedia": tr_noop("Multimedia"),
    "productivity": tr_noop("Productivity"),
    "ai": tr_noop("AI"),
    "games": tr_noop("Games"),
    "other": tr_noop("Other"),
}
#: A tag: lower-case letters and digits, and ``+``, ``.``, ``-`` after the first (``c++``, ``id3``, ``k8s``).
TAG = re.compile(r"[a-z0-9][a-z0-9+.-]{0,19}\Z")
#: How many tags a plugin may give.
MAX_TAGS = 8


def category_caption(category: str) -> str:
    """*category*'s caption in the current language; one this Navigator does not know (a newer index's) is
    *Other*'s, and none is ``""``."""
    from navkit.i18n import tr

    if not category:
        return ""
    return tr(CATEGORIES.get(category, CATEGORIES["other"]))


def kind_line(category: str, tags: tuple[str, ...] | list[str]) -> str:
    """The line the catalogue and the Plugins box show under a plugin's description: its category's caption and
    its tags, ``Development — Tags: git, vcs``; ``""`` for neither."""
    from navkit.i18n import tr

    parts = [category_caption(category)] if category else []
    if tags:
        parts.append(tr("Tags: {tags}").format(tags=", ".join(tags)))
    return " — ".join(parts)


#: One clause of a version range.
CLAUSE = re.compile(r"\s*(>=|<=|==|!=|>|<)\s*([0-9][0-9A-Za-z.*+-]*)\s*\Z")


class ManifestError(ValueError):
    """A ``plugin.toml`` that cannot be used: what is wrong, in one line."""


@dataclass(frozen=True)
class DataPolicy:
    """``[data]``: what *Remove with its data* deletes, without the plugin's code."""

    settings: bool = True
    tables: bool = True
    keybindings: bool = True


@dataclass(frozen=True)
class Manifest:
    """A plugin's ``plugin.toml`` as read: its id, name, version, the plugin API it speaks and its entry point."""

    id: str
    name: str
    version: str
    api: int
    entry: str
    #: The Navigator versions it was tested with; empty for any.
    navigator: str = ""
    description: str = ""
    homepage: str = ""
    license: str = ""
    data: DataPolicy = field(default_factory=DataPolicy)
    #: One of :data:`CATEGORIES`, or ``""`` when it names none.
    category: str = ""
    #: Words to find it by: lower case, at most :data:`MAX_TAGS`.
    tags: tuple[str, ...] = ()
    #: The systems it runs on (:data:`PLATFORMS`), empty for every one: a
    #: plugin that reads ``/proc`` or runs systemctl says ``["linux"]``.
    platforms: tuple[str, ...] = ()
    #: The ``plugin.toml`` it was read from; its directory is the package.
    path: Path | None = None

    @property
    def module(self) -> str:
        """The module ``entry`` names: ``navigator_plugin_git``."""
        return self.entry.partition(":")[0]

    @property
    def package(self) -> str:
        """The top-level package: the directory the manifest is in."""
        return self.module.split(".")[0]

    @property
    def root(self) -> Path | None:
        """The package's directory, where its assets are (``docs/``, ``styles/``...)."""
        return None if self.path is None else self.path.parent


def read(path: Path) -> Manifest:
    """The manifest at *path*.  :class:`ManifestError` when it cannot be
    read or is not one; ``OSError`` is said as such."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        raise ManifestError(f"{path}: {error.strerror or error}") from error
    except UnicodeDecodeError as error:
        raise ManifestError(f"{path}: not UTF-8 text") from error
    return parse(text, path)


def parse(text: str, path: Path | None = None) -> Manifest:
    """*text*, a ``plugin.toml``, checked."""
    import tomllib

    where = f"{path}: " if path is not None else ""
    try:
        table = tomllib.loads(text)
    except tomllib.TOMLDecodeError as error:
        raise ManifestError(f"{where}{error}") from error

    def text_of(key: str, *, required: bool = False) -> str:
        value = table.get(key, "")
        if not isinstance(value, str):
            raise ManifestError(f"{where}{key} is not a string")
        if required and not value.strip():
            raise ManifestError(f"{where}{key} is missing")
        return value.strip()

    plugin_id = text_of("id", required=True)
    if not ID.match(plugin_id):
        raise ManifestError(f"{where}id {plugin_id!r} is not lower-case letters and digits, a letter first")
    api = table.get("api")
    if not isinstance(api, int) or isinstance(api, bool):
        raise ManifestError(f"{where}api is missing or not a whole number")
    entry = text_of("entry", required=True)
    if not ENTRY.match(entry):
        raise ManifestError(f"{where}entry {entry!r} is not package.module:Class")
    navigator = text_of("navigator")
    if navigator:
        _clauses(navigator, where)
    data = table.get("data", {})
    if not isinstance(data, dict):
        raise ManifestError(f"{where}[data] is not a table")
    policy = DataPolicy(**{key: bool(data[key]) for key in ("settings", "tables", "keybindings") if key in data})
    category = text_of("category")
    if category and category not in CATEGORIES:
        raise ManifestError(f"{where}category {category!r} is not one of {', '.join(CATEGORIES)}")
    tags = table.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(tag, str) for tag in tags):
        raise ManifestError(f"{where}tags is not a list of strings")
    if len(tags) > MAX_TAGS:
        raise ManifestError(f"{where}tags: {len(tags)} of them; at most {MAX_TAGS}")
    for tag in tags:
        if not TAG.match(tag):
            raise ManifestError(f"{where}tag {tag!r} is not lower-case letters and digits (and + . -), at most 20")
    platforms = table.get("platforms", [])
    if not isinstance(platforms, list) or not all(isinstance(each, str) for each in platforms):
        raise ManifestError(f"{where}platforms is not a list of strings")
    for each in platforms:
        if each not in PLATFORMS:
            raise ManifestError(f"{where}platform {each!r} is not one of {', '.join(PLATFORMS)}")
    return Manifest(plugin_id, text_of("name", required=True), text_of("version", required=True), api, entry,
                    navigator, text_of("description"), text_of("homepage"), text_of("license"), policy,
                    category=category, tags=tuple(dict.fromkeys(tags)), platforms=tuple(dict.fromkeys(platforms)),
                    path=path)


def this_platform() -> str:
    """This system as :data:`PLATFORMS` names it: ``sys.platform`` less a version (``linux``, ``darwin``)."""
    import sys

    return "linux" if sys.platform.startswith("linux") else sys.platform


def runs_here(platforms: Any, platform: str | None = None) -> bool:
    """Whether a plugin for *platforms* (empty: any) runs on *platform* (this system's)."""
    return not platforms or (platform or this_platform()) in platforms


# -- versions ----------------------------------------------------------------------------------------


def _release(version: str) -> tuple[int, ...]:
    """A version's release numbers: ``0.3.0rc1`` is ``(0, 3, 0)``.  Pre- and
    post-release tags are not compared -- the ranges are about which release
    a plugin was tested with, and a ``packaging`` library is not at hand
    under the ``.deb``."""
    found = re.match(r"\d+(?:\.\d+)*", version.strip())
    if found is None:
        raise ValueError(f"{version!r} is not a version")
    numbers = tuple(int(part) for part in found.group().split("."))
    while len(numbers) > 1 and numbers[-1] == 0:
        numbers = numbers[:-1]
    return numbers


def _clauses(spec: str, where: str = "") -> list[tuple[str, str]]:
    clauses = []
    for part in spec.split(","):
        found = CLAUSE.match(part)
        if found is None:
            raise ManifestError(f"{where}navigator range {spec!r}: {part.strip()!r} is not like >=0.3 or <0.5")
        operator, version = found.groups()
        if "*" in version and (operator not in ("==", "!=") or not version.endswith(".*")):
            raise ManifestError(f"{where}navigator range {spec!r}: * only ends an == or != clause")
        clauses.append((operator, version))
    return clauses


def matches(spec: str, version: str) -> bool:
    """Whether *version* is in *spec* (``>=0.3, <0.5``, ``==0.4.*``); every
    clause must hold.  An empty *spec* is any version."""
    if not spec.strip():
        return True
    have = _release(version)
    for operator, wanted in _clauses(spec):
        if wanted.endswith(".*"):
            prefix = tuple(int(part) for part in wanted[:-2].split("."))
            inside = (have + (0,) * len(prefix))[:len(prefix)] == prefix
            if inside != (operator == "=="):
                return False
            continue
        want = _release(wanted)
        width = max(len(have), len(want))
        left, right = have + (0,) * (width - len(have)), want + (0,) * (width - len(want))
        holds = {">=": left >= right, "<=": left <= right, ">": left > right, "<": left < right,
                 "==": left == right, "!=": left != right}[operator]
        if not holds:
            return False
    return True


def compatible(manifest: Manifest, version: str | None = None, apis: Any = None) -> str:
    """Why *manifest*'s plugin cannot load in this Navigator, or ``""``: an
    ``api`` it does not speak, or a version outside the plugin's range."""
    from navigator import plugin

    if version is None:
        from navigator import __version__ as version
    supported = plugin.SUPPORTED_APIS if apis is None else apis
    if manifest.api not in supported:
        return (f"written for plugin API {manifest.api}; this Navigator speaks "
                f"{', '.join(str(each) for each in sorted(supported))}")
    if not matches(manifest.navigator, version):
        return f"made for Navigator {manifest.navigator}; this is {version}"
    if not runs_here(manifest.platforms):
        return f"made for {', '.join(manifest.platforms)}; this is {this_platform()}"
    return ""
