"""The plugins Navigator installed itself: ``$XDG_DATA_HOME/navigator/plugins/``.

::

    plugins/
      git/active                  the version in use: "1.2.0"
      git/1.2.0/lib/...           the plugin's wheel and its dependencies' wheels, unpacked
      git/1.2.0/INSTALLED.json    what it came from, its sha256s, its dependencies, its files
      pending.json                removals waiting for the next start

**Everything takes effect when Navigator next starts**: installing writes a
new version directory and points ``active`` at it, and Navigator keeps running
the code it imported; removing is written to ``pending.json`` and done by
:func:`apply_pending` before any plugin is imported, with the plugin's data
too when asked (*purge*: what its manifest's ``[data]`` names, deleted without
running a line of the plugin).  Enabled and disabled are ``[plugins]
disabled`` in ``navigator.ini`` (:func:`set_enabled`), for every plugin
whatever installed it.

A version directory is unpacked under a temporary name and renamed into place
once whole, and ``INSTALLED.json`` is written into it before that: a version
without one is an install that did not finish, never loaded and pruned at the
next start.

**The store must be the user's own**: a directory of it another user could
write to would let them put code into Navigator, so :func:`check_safe`
refuses it, as ssh refuses a ``~/.ssh`` others can write.  Navigator run as
root (``sudo -E``) with a user's ``XDG_DATA_HOME`` therefore loads none of
that user's plugins.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import sqlite3
import stat
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path, PurePosixPath
from typing import TYPE_CHECKING, Any, Iterable

from navigator.lib.plugins import manifest as manifests

if TYPE_CHECKING:
    from navigator.lib.plugins.wheel import Wheel

# The wheel reader (``email``, ``csv``, ``sysconfig``) and ``zipfile`` are
# imported where a wheel or zip is installed: every start imports this module
# for :func:`active` and :func:`apply_pending`, which need neither.

__all__ = ["Installed", "StoreError", "active", "apply_pending", "base", "check_safe", "find", "install_wheels",
           "install_zip", "installed", "mark_removal", "set_enabled"]

#: ``INSTALLED.json``, the record of a finished install.
RECORD = "INSTALLED.json"
#: Removals that wait for the next start.
PENDING = "pending.json"


class StoreError(Exception):
    """An install or removal that cannot be done: why, in words for the user."""


def base() -> Path:
    """``$XDG_DATA_HOME/navigator/plugins``."""
    from navigator.settings import data_dir

    return data_dir() / "plugins"


def check_safe(path: Path) -> None:
    """``StoreError`` unless *path* -- and the directory it is in -- belong to
    the user Navigator runs as and no one else can write to them.  A path not
    there yet is fine.  Group write is allowed when the group is the user's
    own (a user private group, the ``umask 002`` distributions' default), as
    OpenSSH allows it."""
    for each in (path.parent, path):
        try:
            info = each.stat()
        except FileNotFoundError:
            continue
        if info.st_uid != os.geteuid():
            raise StoreError(f"{each} belongs to another user; no plugin is loaded from it")
        if info.st_mode & stat.S_IWOTH or (info.st_mode & stat.S_IWGRP and not _private_group(info.st_gid)):
            raise StoreError(f"{each} can be written by others; no plugin is loaded from it "
                             f"(chmod go-w {each})")


def _private_group(gid: int) -> bool:
    """Whether *gid* is a group of the user alone: their own, with no other members."""
    import grp
    import pwd

    try:
        group = grp.getgrgid(gid)
        user = pwd.getpwuid(os.geteuid())
    except KeyError:
        return False
    return group.gr_name == user.pw_name and set(group.gr_mem) <= {user.pw_name}


def _make(path: Path) -> None:
    """*path* and what is missing above it, each made ``0755`` -- not group
    writable whatever the umask, so :func:`check_safe` holds for what the
    store made itself."""
    missing = []
    while not path.exists():
        missing.append(path)
        path = path.parent
    for each in reversed(missing):
        each.mkdir(mode=0o755, exist_ok=True)
        os.chmod(each, 0o755)


# -- what is installed ---------------------------------------------------------------------------------


@dataclass
class Installed:
    """One plugin in the store, at its active version."""

    id: str
    version: str
    #: ``plugins/<id>/<version>``.
    path: Path
    #: The plugin's import package, in ``lib/``.
    package: str
    #: ``file:PATH``, ``url:URL``, later ``index:ID``.
    source: str = ""
    sha256: str = ""
    #: Installed from a file or address no index vouched for.
    unreviewed: bool = True
    #: ``[(name, version)]``: the dependency wheels unpacked beside it.
    dependencies: list[list[str]] = field(default_factory=list)
    installed_at: float = 0.0
    #: Waiting for the next start to be removed (and its data with it: *purge*).
    removing: bool = False
    purge: bool = False

    @property
    def lib(self) -> Path:
        """The directory its package and dependency wheels are unpacked into."""
        return self.path / "lib"

    @property
    def manifest_path(self) -> Path:
        """Its ``plugin.toml``, in its package under :attr:`lib`."""
        return self.lib / self.package / manifests.FILE

    def record(self) -> dict[str, Any]:
        """The fields the store's record file keeps: all but :attr:`path`, :attr:`removing` and :attr:`purge`."""
        data = asdict(self)
        for key in ("path", "removing", "purge"):
            data.pop(key)
        return data


def _read_record(path: Path) -> Installed | None:
    try:
        data = json.loads((path / RECORD).read_text(encoding="utf-8"))
        return Installed(path=path, **{key: value for key, value in data.items()
                                       if key in Installed.__dataclass_fields__ and key != "path"})
    except (OSError, ValueError, TypeError):
        return None


def installed(where: Path | None = None) -> list[Installed]:
    """Every plugin in the store at its active version, removals pending
    included (marked), by id."""
    root = base() if where is None else where
    pending = _pending(root)
    found = []
    try:
        names = sorted(root.iterdir()) if root.is_dir() else []
    except OSError:
        return []
    for place in names:
        if not place.is_dir() or not manifests.ID.match(place.name):
            continue
        try:
            version = (place / "active").read_text(encoding="utf-8").strip()
        except OSError:
            continue
        record = _read_record(place / version) if version and "/" not in version else None
        if record is None:
            continue
        removal = pending.get("remove", {}).get(record.id)
        if removal is not None:
            record.removing, record.purge = True, bool(removal.get("purge"))
        found.append(record)
    return found


def active(where: Path | None = None) -> list[Installed]:
    """What the loader loads from the store: :func:`installed` but those
    being removed.  ``StoreError`` when the store is not safe to load from."""
    root = base() if where is None else where
    check_safe(root)
    return [each for each in installed(root) if not each.removing]


def find(plugin_id: str, where: Path | None = None) -> Installed | None:
    """The plugin *plugin_id* installed in the store (*where*, else the user's), or None."""
    return next((each for each in installed(where) if each.id == plugin_id), None)


# -- pending removals ---------------------------------------------------------------------------------


def _pending(root: Path) -> dict[str, Any]:
    try:
        data = json.loads((root / PENDING).read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _write_json(path: Path, data: Any) -> None:
    from navigator.settings import write_atomically

    write_atomically(path, json.dumps(data, indent=2, sort_keys=True) + "\n")


def mark_removal(plugin_id: str, *, purge: bool = False, where: Path | None = None) -> Installed:
    """*plugin_id* removed at the next start -- with its data, *purge*: what
    its manifest's ``[data]`` says, read now, while the plugin is there."""
    root = base() if where is None else where
    record = find(plugin_id, root)
    if record is None:
        raise StoreError(f"{plugin_id} is not installed in {root}")
    policy = {"settings": True, "tables": True, "keybindings": True}
    try:
        policy = asdict(manifests.read(record.manifest_path).data)
    except manifests.ManifestError:
        pass  # unreadable: everything named plugin_<id> is its, whatever it said
    pending = _pending(root)
    pending.setdefault("remove", {})[plugin_id] = {"purge": purge, "data": policy}
    _write_json(root / PENDING, pending)
    record.removing, record.purge = True, purge
    return record


def _clear_removal(root: Path, plugin_id: str) -> None:
    pending = _pending(root)
    if plugin_id in pending.get("remove", {}):
        del pending["remove"][plugin_id]
        _write_json(root / PENDING, pending)


@dataclass
class Places:
    """The files a purge edits: navigator.ini, keybindings.ini, the database."""

    settings: Path
    keybindings: Path
    database: Path | None


def apply_pending(places: Places, where: Path | None = None) -> list[str]:
    """At start, before any plugin is imported: the removals waiting, each
    with its data when purged, and what is left of old versions and
    unfinished installs.  What was done, as lines for the terminal."""
    root = base() if where is None else where
    if not root.is_dir():
        return []
    said = []
    pending = _pending(root)
    for plugin_id, removal in list(pending.get("remove", {}).items()):
        if not manifests.ID.match(plugin_id):
            continue
        shutil.rmtree(root / plugin_id, ignore_errors=True)
        if removal.get("purge"):
            said += purge(plugin_id, places, removal.get("data") or {})
        said.append(f"plugin {plugin_id}: removed" + (" with its data" if removal.get("purge") else ""))
        del pending["remove"][plugin_id]
    if pending.get("remove") == {} and (root / PENDING).exists():
        (root / PENDING).unlink()
    for place in root.iterdir():
        if not place.is_dir():
            continue
        try:
            keep = (place / "active").read_text(encoding="utf-8").strip()
        except OSError:
            keep = ""
        for version in place.iterdir():
            if version.is_dir() and version.name != keep:
                shutil.rmtree(version, ignore_errors=True)
    return said


def purge(plugin_id: str, places: Places, policy: dict[str, Any]) -> list[str]:
    """What *plugin_id* kept, by name: its ``[plugin_<id>*]`` sections of
    ``navigator.ini`` and ``keybindings.ini``, its ``plugin_<id>_*`` tables,
    its data and cache directories -- each as *policy* (its manifest's
    ``[data]``) allows; the directories always."""
    from navigator.settings import cache_dir, data_dir

    said = []
    owned = re.compile(rf"plugin_{re.escape(plugin_id)}(_\w*)?\Z")
    if policy.get("settings", True):
        said += _drop_sections(places.settings, owned)
    if policy.get("keybindings", True):
        said += _drop_sections(places.keybindings, owned)
    if policy.get("tables", True) and places.database is not None and places.database.is_file():
        said += _drop_tables(places.database, plugin_id)
    for place in (data_dir() / "plugin-data" / plugin_id, cache_dir() / "plugin-cache" / plugin_id):
        if place.exists():
            shutil.rmtree(place, ignore_errors=True)
            said.append(f"plugin {plugin_id}: {place} deleted")
    return said


def _drop_sections(path: Path, owned: re.Pattern[str]) -> list[str]:
    """The ``[NAME]`` sections *owned* matches taken out of the ini file at
    *path*, each from its header to the next; the rest as it was, comments
    and all."""
    from navigator.settings import write_atomically

    try:
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    except OSError:
        return []
    kept, dropped, skipping = [], [], False
    for line in lines:
        header = re.match(r"\s*\[([^\]]+)\]\s*$", line)
        if header is not None:
            skipping = bool(owned.match(header.group(1).strip()))
            if skipping:
                dropped.append(header.group(1).strip())
        if not skipping:
            kept.append(line)
    if dropped:
        write_atomically(path, "".join(kept))
    return [f"{path.name}: [{name}] removed" for name in dropped]


def _drop_tables(path: Path, plugin_id: str) -> list[str]:
    """The ``plugin_<id>_*`` tables dropped from the database at *path*, and
    their schema records with them -- on the file, before Navigator opens it."""
    from navkit.database import SCHEMA_TABLE

    prefix = f"plugin_{plugin_id}_"
    try:
        connection = sqlite3.connect(path)
    except sqlite3.Error as error:
        return [f"{path.name}: {error}"]
    try:
        with connection:
            names = [row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
                     if row[0].startswith(prefix)]
            for name in names:
                connection.execute(f'DROP TABLE IF EXISTS "{name}"')
            has_schema = connection.execute("SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?",
                                            (SCHEMA_TABLE,)).fetchone()
            if names and has_schema:
                connection.executemany(f'DELETE FROM "{SCHEMA_TABLE}" WHERE name = ?', [(name,) for name in names])
    except sqlite3.Error as error:
        return [f"{path.name}: {error}"]
    finally:
        connection.close()
    return [f"{path.name}: table {name} dropped" for name in names]


# -- enabled and disabled ------------------------------------------------------------------------------


def set_enabled(plugin_id: str, enabled: bool, settings_path: Path, live: Any = None) -> bool:
    """``[plugins] disabled`` in *settings_path* without *plugin_id*
    (*enabled*) or with it; also in *live* (the running ``SETTINGS``) when
    given.  Whether anything changed."""
    from navigator.lib.plugins import configured
    from navigator.settings import Settings, write_atomically

    file = Settings()
    if settings_path.exists():
        file.load(settings_path)
    section = file.extras.setdefault("plugins", {})
    _, names = configured(section)
    wanted = [name for name in names if name != plugin_id] + ([] if enabled else [plugin_id])
    if wanted == list(names):
        return False
    if wanted:
        section["disabled"] = ", ".join(wanted)
    else:
        section.pop("disabled", None)
    write_atomically(settings_path, file.render())
    if live is not None:
        live.extras.setdefault("plugins", {}).update(section)
        if not wanted:
            live.extras["plugins"].pop("disabled", None)
    return True


# -- installing ----------------------------------------------------------------------------------------


def environment() -> dict[str, str]:
    """The distributions Navigator's Python has, by canonical name: its own
    dependencies, what pip put there.  Its ``site-packages`` only: a plugin
    this store installed puts its own ``lib/`` on ``sys.path`` when it loads,
    and reading that too would take the running plugin (and the libraries it
    brought) for a pip install -- refusing to update it."""
    import importlib.metadata

    from navigator.lib.plugins import _site_packages
    from navigator.lib.plugins.wheel import canonical

    found: dict[str, str] = {}
    for distribution in importlib.metadata.distributions(path=_site_packages()):
        name = distribution.metadata["Name"]
        if name:
            found.setdefault(canonical(name), distribution.version)
    return found


def _satisfies(spec: str, version: str) -> bool | None:
    """Whether *version* is in *spec*; None when *spec* uses what
    :func:`manifest.matches` does not read (``~=`` is turned into its two
    clauses, ``===`` is not read)."""
    clauses = []
    for part in [part.strip() for part in spec.split(",") if part.strip()]:
        if part.startswith("~="):
            wanted = part[2:].strip()
            numbers = wanted.split(".")
            clauses += [f">={wanted}"] + ([f"=={'.'.join(numbers[:-1])}.*"] if len(numbers) > 1 else [])
        else:
            clauses.append(part)
    try:
        return manifests.matches(", ".join(clauses), version)
    except (manifests.ManifestError, ValueError):
        return None


@dataclass
class Outcome:
    """What an install did, and what it said."""

    record: Installed
    notes: list[str] = field(default_factory=list)


def _others(root: Path, plugin_id: str) -> dict[str, tuple[str, str]]:
    """The dependencies the other installed plugins brought: ``{name: (version, plugin)}``."""
    from navigator.lib.plugins.wheel import canonical

    found: dict[str, tuple[str, str]] = {}
    for record in installed(root):
        if record.id == plugin_id or record.removing:
            continue
        for name, version in record.dependencies:
            found.setdefault(canonical(name), (version, record.id))
    return found


def resolve(plugin: Wheel, dependencies: list[Wheel], plugin_id: str, *, have: dict[str, str],
            others: dict[str, tuple[str, str]]) -> tuple[list[Wheel], list[str]]:
    """The dependency wheels to unpack beside *plugin*, and notes.
    ``StoreError`` for a requirement nothing meets, or a dependency that
    differs from Navigator's own or another plugin's of the same name: one
    Python holds one version of a module."""
    pool = {wheel.key: wheel for wheel in dependencies}
    notes: list[str] = []
    wanted: list[Wheel] = []
    used: set[str] = set()
    queue = [(plugin, requirement) for requirement in plugin.requires]
    while queue:
        owner, requirement = queue.pop(0)
        if requirement.extra_only:
            continue
        if requirement.marker:
            notes.append(f"{owner.name} needs {requirement.name} only where {requirement.marker}: not checked")
        if requirement.name in have:
            ok = _satisfies(requirement.spec, have[requirement.name]) if requirement.spec else True
            if ok is False and not requirement.marker:
                raise StoreError(f"{owner.name} needs {requirement.name} {requirement.spec}; "
                                 f"Navigator has {have[requirement.name]}")
            continue
        if requirement.name in pool:
            wheel = pool[requirement.name]
            ok = _satisfies(requirement.spec, wheel.version) if requirement.spec else True
            if ok is False:
                raise StoreError(f"{owner.name} needs {requirement.name} {requirement.spec}; "
                                 f"{wheel.path.name} is {wheel.version}")
            if requirement.name not in used:
                used.add(requirement.name)
                wanted.append(wheel)
                queue += [(wheel, each) for each in wheel.requires]
            continue
        if requirement.marker:
            continue
        raise StoreError(f"{owner.name} needs {requirement.name}{' ' + requirement.spec if requirement.spec else ''}"
                         f": give its wheel too (nav plugin install PLUGIN.whl DEPENDENCY.whl...)")
    for wheel in wanted:
        if wheel.key in others and others[wheel.key][0] != wheel.version:
            version, owner_id = others[wheel.key]
            raise StoreError(f"{wheel.name} {wheel.version} differs from the {version} plugin {owner_id} has; "
                             f"one Navigator holds one version of it")
    for key, wheel in pool.items():
        if key not in used:
            notes.append(f"{wheel.path.name} is not needed and is left out")
    return wanted, notes


def install_wheels(plugin_path: Path, dependency_paths: Iterable[Path] = (), *, source: str = "",
                   unreviewed: bool = True, where: Path | None = None,
                   have: dict[str, str] | None = None) -> Outcome:
    """The plugin wheel at *plugin_path*, and those of *dependency_paths* it
    needs, installed in the store and made its active version (at the next
    start).  ``StoreError`` -- nothing written -- when it is not a plugin, is
    for another Python, platform or Navigator, or its dependencies do not fit."""
    from navigator.lib.plugins.wheel import WheelError, fits, open_wheel

    root = base() if where is None else where
    check_safe(root)
    try:
        plugin = open_wheel(plugin_path)
        dependencies = [open_wheel(path) for path in dependency_paths]
    except WheelError as error:
        raise StoreError(str(error)) from error
    for wheel in (plugin, *dependencies):
        why = fits(wheel)
        if why:
            raise StoreError(why)
    if len(plugin.plugin_packages) != 1:
        raise StoreError(f"{plugin_path.name} is not a Navigator plugin: no package of it has a plugin.toml"
                         if not plugin.plugin_packages else
                         f"{plugin_path.name} has more than one plugin.toml: {', '.join(plugin.plugin_packages)}")
    package = plugin.plugin_packages[0]
    manifest = _manifest(plugin.manifest_text(package), plugin_path, package)
    have = environment() if have is None else have
    if plugin.key in have:
        raise StoreError(f"{plugin.name} is installed in Navigator's Python already (pip); "
                         f"that copy is the one loaded")
    wanted, notes = resolve(plugin, dependencies, manifest.id, have=have, others=_others(root, manifest.id))
    notes = plugin.notes + [note for wheel in wanted for note in wheel.notes] + notes

    def unpack(target: Path) -> list[str]:
        files: list[str] = []
        for wheel in (plugin, *wanted):
            try:
                files += _unpack(wheel, target, files)
            except WheelError as error:
                raise StoreError(str(error)) from error
        return files

    record = Installed(manifest.id, manifest.version, root / manifest.id / manifest.version, package,
                       source or f"file:{plugin_path}", plugin.sha256, unreviewed,
                       [[wheel.name, wheel.version] for wheel in wanted], time.time())
    _place(root, record, unpack)
    return Outcome(record, notes)


def _unpack(wheel: Wheel, target: Path, already: list[str]) -> list[str]:
    """*wheel* into *target* beside what is there (``Wheel.unpack`` wants a
    new directory): a file two wheels both have refuses the install."""
    from navigator.lib.plugins.wheel import WheelError

    clash = {where for _, where in wheel.members} & set(already)
    if clash:
        raise WheelError(f"{wheel.path.name} has {sorted(clash)[0]}, which another wheel installs too")
    staging = target.parent / f".{wheel.key}"
    written = wheel.unpack(staging)
    for name in written:
        destination = target / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        os.replace(staging / name, destination)
    shutil.rmtree(staging, ignore_errors=True)
    return written


def _manifest(text: str, origin: Path, package: str) -> manifests.Manifest:
    try:
        manifest = manifests.parse(text, origin)
    except manifests.ManifestError as error:
        raise StoreError(str(error)) from error
    if manifest.package != package:
        raise StoreError(f"{origin.name}: its plugin.toml's entry {manifest.entry} is not in {package}/")
    why = manifests.compatible(manifest)
    if why:
        raise StoreError(f"{manifest.id} {manifest.version}: {why}")
    return manifest


def _place(root: Path, record: Installed, fill: Any) -> None:
    """A new version directory for *record*, filled by *fill(lib)* under a
    temporary name, its ``INSTALLED.json`` written, renamed into place, and
    ``active`` pointed at it; the removal of the plugin, if one was waiting,
    called off."""
    from navigator.settings import write_atomically

    home = root / record.id
    _make(home)
    check_safe(root)
    staging = home / f".installing-{record.version}-{os.getpid()}"
    shutil.rmtree(staging, ignore_errors=True)
    try:
        _make(staging / "lib")
        files = fill(staging / "lib")
        _write_json(staging / RECORD, {**record.record(), "files": files})
        if record.path.exists():
            # The same version again: the old copy goes, the new takes its place.
            shutil.rmtree(record.path)
        os.replace(staging, record.path)
    except BaseException:
        shutil.rmtree(staging, ignore_errors=True)
        raise
    write_atomically(home / "active", record.version + "\n")
    _clear_removal(root, record.id)


def install_zip(path: Path, *, source: str = "", unreviewed: bool = True, where: Path | None = None) -> Outcome:
    """A ``.zip`` holding a plugin's package -- ``pkg/plugin.toml`` at its top,
    or one directory down (``project/pkg/plugin.toml``, as an archive of a
    repository has it) -- installed as a wheel would be.  It can bring no
    dependencies: a wheel can."""
    import zipfile

    from navigator.lib.plugins.wheel import sha256_of

    root = base() if where is None else where
    check_safe(root)
    if not zipfile.is_zipfile(path):
        raise StoreError(f"{path.name} is not a zip file")
    with zipfile.ZipFile(path) as archive:
        names = [info.filename for info in archive.infolist() if not info.filename.endswith("/")]
        manifests_found = [name for name in names
                           if PurePosixPath(name).name == manifests.FILE and len(PurePosixPath(name).parts) in (2, 3)]
        if len(manifests_found) != 1:
            raise StoreError(f"{path.name} holds {'no' if not manifests_found else 'more than one'} plugin package "
                             f"(a directory with a {manifests.FILE})")
        manifest_name = manifests_found[0]
        prefix = str(PurePosixPath(manifest_name).parent)
        package = PurePosixPath(prefix).name
        manifest = _manifest(archive.read(manifest_name).decode("utf-8"), path, package)
        members = [name for name in names if name.startswith(prefix + "/")]
        for name in members:
            if name.startswith("/") or ".." in PurePosixPath(name).parts:
                raise StoreError(f"{name!r} would be written outside the plugin's directory")
        if sum(archive.getinfo(name).file_size for name in members) > 512 * 1024 * 1024:
            raise StoreError(f"{path.name} unpacks to more than 512 MB")

        def fill(lib: Path) -> list[str]:
            written = []
            for name in members:
                where_to = PurePosixPath(package) / PurePosixPath(name).relative_to(prefix)
                destination = lib / where_to
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(archive.read(name))
                written.append(str(where_to))
            return written

        record = Installed(manifest.id, manifest.version, root / manifest.id / manifest.version, package,
                           source or f"file:{path}", sha256_of(path), unreviewed, [], time.time())
        _place(root, record, fill)
    return Outcome(record, [])
