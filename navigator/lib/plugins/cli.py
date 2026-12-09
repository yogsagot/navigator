"""``nav plugin ...``: the plugins from the command line, without a screen.

::

    nav plugin list
    nav plugin info ID
    nav plugin search [WORDS...]
    nav plugin install ID[==VERSION]
    nav plugin install [--yes] PLUGIN.whl|PLUGIN.zip|https://... [DEPENDENCY.whl|URL ...]
    nav plugin update [ID]
    nav plugin remove [--purge] ID
    nav plugin enable ID
    nav plugin disable ID
    nav plugin new ID [--name NAME] [--dir DIR]
    nav plugin check [PATH]

Every change takes effect when Navigator next starts (:mod:`.store`).  An id
is installed from the plugin index (:mod:`.index`), which reviewed it and pins
every wheel by sha256.  A file or an address is a source no index vouched
for: installing from one is asked first (``--yes`` answers for a script), as
it runs code with the user's rights.
The messages are English, as the command line's help is.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable, TextIO

from navigator.lib.plugins import index, store
from navigator.lib.plugins.manifest import CATEGORIES

#: The words after ``nav plugin`` this module answers; anything else is a directory to open.
VERBS = ("list", "info", "search", "install", "update", "remove", "enable", "disable", "new", "check")
#: An install by id from the index: ``git`` or ``git==1.2.0``.
BY_ID = re.compile(r"(?P<id>[a-z][a-z0-9]*)(==(?P<version>[0-9][\w.+!-]*))?\Z")
#: The most a download may be.
MAX_DOWNLOAD = 512 * 1024 * 1024
#: Seconds a download may stall.
TIMEOUT = 30
#: What :func:`main` says after a change.
NEXT_START = "It takes effect when Navigator next starts."


#: The options before the verb that take a value.
_VALUED = ("--config", "--index")


def wants(argv: list[str]) -> bool:
    """Whether *argv* is ``plugin [OPTIONS] VERB ...``: a plugin command, not a
    directory called *plugin*.  The options before the verb (``--config PATH``,
    ``--index URL``, ``--help``) are skipped to find it."""
    if not argv or argv[0] != "plugin":
        return False
    words = iter(argv[1:])
    for word in words:
        if word in ("-h", "--help"):
            return True
        if word in _VALUED:
            next(words, None)
        elif not word.startswith(tuple(option + "=" for option in _VALUED)):
            return word in VERBS
    return False


def parser() -> argparse.ArgumentParser:
    """The argument parser of ``nav plugin``: its options and one subcommand a verb."""
    top = argparse.ArgumentParser(prog="nav plugin", description="Install, remove, enable and disable plugins. "
                                  + NEXT_START)
    top.add_argument("--config", metavar="PATH", type=Path, default=None,
                     help="the navigator.ini whose [plugins] section enable/disable/list read and write")
    top.add_argument("--index", metavar="URL", action="append", default=None,
                     help="the plugin index to use (https:// or file://), instead of [plugins] index "
                          "or the published one; may be given more than once")
    verbs = top.add_subparsers(dest="verb", required=True)
    verbs.add_parser("list", help="every plugin found, where it came from and its state")
    info = verbs.add_parser("info", help="what one plugin's plugin.toml says, and where it is")
    info.add_argument("id")
    search = verbs.add_parser("search", help="the plugin index's plugins, those with every word given (in the "
                                             "id, name, description or tags)")
    search.add_argument("words", nargs="*")
    search.add_argument("--category", default="", help="only those of this category (--categories lists them)")
    search.add_argument("--categories", action="store_true", help="list the categories a plugin may name")
    install = verbs.add_parser("install", help="a plugin from the plugin index by its id (ID or ID==VERSION), "
                                               "or its wheel or zip from a file or an https address with the "
                                               "wheels of what it needs")
    install.add_argument("source")
    install.add_argument("dependencies", nargs="*", metavar="dependency")
    install.add_argument("--yes", "-y", action="store_true",
                         help="do not ask before installing from a source no index vouched for")
    update = verbs.add_parser("update", help="the plugins installed from the index that it has newer releases of")
    update.add_argument("id", nargs="?")
    remove = verbs.add_parser("remove", help="a plugin Navigator installed")
    remove.add_argument("id")
    remove.add_argument("--purge", action="store_true",
                        help="with its settings, key bindings, tables and files")
    for verb in ("enable", "disable"):
        verbs.add_parser(verb, help=f"{verb} a plugin, however it was installed").add_argument("id")
    new = verbs.add_parser("new", help="a new plugin's project: the package, its plugin.toml, a dialog, a test")
    new.add_argument("id", help="lower-case letters and digits, a letter first")
    new.add_argument("--name", default="", help="what it is called (default: the id, capitalised)")
    new.add_argument("--dir", type=Path, default=None, help="where (default: ./navigator-plugin-ID)")
    check = verbs.add_parser("check", help="what would keep a plugin out of Navigator or the plugin index")
    check.add_argument("path", nargs="?", type=Path, default=Path("."), help="its project or package (default: .)")
    check.add_argument("--no-load", action="store_true", help="do not import it")
    return top


def main(argv: list[str], *, out: TextIO | None = None, ask: Callable[[str], bool] | None = None) -> int:
    """``nav plugin`` *argv* (after ``plugin``); its exit status."""
    return _main(argv, sys.stdout if out is None else out, ask or _ask)


def _main(argv: list[str], out: TextIO, ask: Callable[[str], bool]) -> int:
    args = parser().parse_args(argv)
    from navigator.settings import config_path

    settings_path = args.config or config_path()
    try:
        if args.verb == "list":
            return _list(settings_path, out)
        if args.verb == "info":
            return _info(args.id, settings_path, out)
        if args.verb == "new":
            return _new(args, out)
        if args.verb == "check":
            return _check(args, out)
        if args.verb == "search":
            return _search(args, settings_path, out)
        if args.verb == "install":
            return _install(args, settings_path, out, ask)
        if args.verb == "update":
            return _update(args, settings_path, out)
        if args.verb == "remove":
            record = store.mark_removal(args.id, purge=args.purge)
            print(f"{record.id} {record.version} will be removed"
                  + (" with its settings and data" if args.purge else "") + ". " + NEXT_START, file=out)
            return 0
        changed = store.set_enabled(args.id, args.verb == "enable", settings_path)
        state = "enabled" if args.verb == "enable" else "disabled"
        print(f"{args.id} is {state}" + (". " + NEXT_START if changed else " already."), file=out)
        return 0
    except (store.StoreError, index.IndexError_) as error:
        print(f"nav plugin: {error}", file=sys.stderr)
        return 1


def _new(args: argparse.Namespace, out: TextIO) -> int:
    from navigator.lib.plugins import authoring

    where = args.dir or Path(f"navigator-plugin-{args.id}")
    try:
        authoring.new(args.id, where, name=args.name)
    except ValueError as error:
        raise store.StoreError(str(error)) from error
    print(f"{where}: a plugin {args.id}.  Try it: nav --plugin-dev {where}; check it: nav plugin check {where}",
          file=out)
    return 0


def _check(args: argparse.Namespace, out: TextIO) -> int:
    from navigator.lib.plugins import authoring

    report = authoring.check(args.path, load=not args.no_load)
    for line in report.passed:
        print(f"  ok       {line}", file=out)
    for line in report.warnings:
        print(f"  warning  {line}", file=out)
    for line in report.errors:
        print(f"  error    {line}", file=out)
    print("Fit for Navigator." if report.ok else f"{len(report.errors)} error(s).", file=out)
    return 0 if report.ok else 1


def _ask(question: str) -> bool:
    if not sys.stdin.isatty():
        print(f"nav plugin: {question} -- not asked, there is no terminal; --yes answers", file=sys.stderr)
        return False
    return input(f"{question} [y/N] ").strip().lower() in ("y", "yes")


def _found(settings_path: Path) -> Any:
    """Every plugin there is, as the next start will find them, nothing imported."""
    from navigator.lib.plugins import Plugins, configured
    from navigator.settings import Settings, cache_dir

    file = Settings()
    if settings_path.exists():
        file.load(settings_path)
    _, disabled = configured(file.extras.get("plugins", {}))
    installed = store.installed()
    try:
        store.check_safe(store.base())
    except store.StoreError as error:
        print(f"nav plugin: {error}", file=sys.stderr)
    return Plugins.discover(disabled=disabled, cache=cache_dir() / "plugins.json", store=installed)


def _list(settings_path: Path, out: TextIO) -> int:
    found = _found(settings_path)
    removing = {each.id for each in store.installed() if each.removing}
    if not found.items:
        print(f"No plugins.  Installed ones go in {store.base()}; see `nav plugin install`.", file=out)
        return 0
    rows = []
    for record in found:
        version = record.manifest.version if record.manifest is not None else "?"
        state = "remove at next start" if record.name in removing else _state(record.state)
        if record.error:
            state += f": {record.error}"
        rows.append((record.name, version, state, record.source))
    widths = [max(len(row[column]) for row in rows) for column in range(3)]
    for row in rows:
        print("  ".join(cell.ljust(width) for cell, width in zip(row[:3], widths)) + "  " + row[3], file=out)
    for problem in found.problems:
        print(f"  {problem}", file=out)
    return 0


def _state(state: str) -> str:
    """A loader's state as the next start sees it: ``found`` is what will load."""
    return "enabled" if state == "found" else state


def _info(plugin_id: str, settings_path: Path, out: TextIO) -> int:
    record = _found(settings_path).get(plugin_id)
    if record is None or record.manifest is None:
        raise store.StoreError(f"there is no plugin {plugin_id}" if record is None else record.error)
    manifest = record.manifest
    lines = [("id", manifest.id), ("name", manifest.name), ("version", manifest.version),
             ("description", manifest.description),
             ("category", f"{manifest.category} ({CATEGORIES[manifest.category]})" if manifest.category else ""),
             ("tags", ", ".join(manifest.tags)),
             ("homepage", manifest.homepage), ("license", manifest.license),
             ("plugin API", str(manifest.api)), ("Navigator", manifest.navigator or "any"),
             ("state", _state(record.state) + (f": {record.error}" if record.error else "")),
             ("from", record.source),
             ("package", str(manifest.root))]
    installed = store.find(plugin_id)
    if installed is not None:
        lines += [("sha256", installed.sha256), ("reviewed", "no" if installed.unreviewed else "yes"),
                  ("needs", ", ".join(f"{name} {version}" for name, version in installed.dependencies) or "nothing")]
    for key, value in lines:
        if value:
            print(f"{key + ':':13} {value}", file=out)
    return 0


def _index(args: argparse.Namespace, settings_path: Path, out: TextIO) -> index.Index:
    """The plugin index: ``--index``, else ``[plugins] index``, else the published one; its notes said."""
    from navigator.settings import Settings

    where = args.index
    if not where:
        file = Settings()
        if settings_path.exists():
            file.load(settings_path)
        where = index.addresses(file)
    found = index.fetch(where)
    for note in found.notes:
        print(f"  {note}", file=out)
    return found


def _search(args: argparse.Namespace, settings_path: Path, out: TextIO) -> int:
    if args.categories:
        for category, caption in CATEGORIES.items():
            print(f"{category:16} {caption}", file=out)
        return 0
    if args.category and args.category not in CATEGORIES:
        print(f"nav plugin: no category {args.category}; one of {', '.join(CATEGORIES)}", file=sys.stderr)
        return 2
    found = _index(args, settings_path, out)
    have = {each.id: each.version for each in store.installed()}
    entries = found.search(" ".join(args.words), args.category)
    if not entries:
        what = " ".join(args.words) or "any plugin"
        print(f"Nothing in the plugin index has {what}" + (f" in {args.category}" if args.category else "") + ".",
              file=out)
        return 0
    for entry in entries:
        usable = entry.usable()
        newest = usable[0].version if usable else "-"
        mark = f"  (installed: {have[entry.id]})" if entry.id in have else ""
        kind = f"  [{entry.category}]" if entry.category else ""
        print(f"{entry.id:16} {newest:10} {entry.name}{kind}{mark}", file=out)
        if entry.description:
            print(f"{'':16} {'':10} {entry.description}", file=out)
        if entry.tags:
            print(f"{'':16} {'':10} tags: {', '.join(entry.tags)}", file=out)
        if not usable:
            print(f"{'':16} {'':10} (no release for this Navigator, Python or machine)", file=out)
    return 0


def _update(args: argparse.Namespace, settings_path: Path, out: TextIO) -> int:
    found = _index(args, settings_path, out)
    pending = [(record, release) for record, release in index.updates(found)
               if args.id is None or record.id == args.id]
    if not pending:
        print(("No newer release of " + args.id if args.id else "Every plugin from the index is up to date")
              + ".", file=out)
        return 0
    for record, release in pending:
        outcome = index.install(found, record.id, release.version, out=out)
        for note in outcome.notes:
            print(f"  {note}", file=out)
        print(f"{record.id} {record.version} -> {release.version}. " + NEXT_START, file=out)
    return 0


def _install(args: argparse.Namespace, settings_path: Path, out: TextIO, ask: Callable[[str], bool]) -> int:
    by_id = BY_ID.match(args.source)
    if by_id is not None and not args.dependencies and not Path(args.source).exists():
        found = _index(args, settings_path, out)
        outcome = index.install(found, by_id["id"], by_id["version"], out=out)
        for note in outcome.notes:
            print(f"  {note}", file=out)
        record = outcome.record
        needs = ", ".join(f"{name} {version}" for name, version in record.dependencies)
        print(f"{record.id} {record.version} installed from the plugin index" + (f" with {needs}" if needs else "")
              + ". " + NEXT_START, file=out)
        return 0
    sources = [args.source, *args.dependencies]
    if not args.yes and not ask(f"Install {args.source}?  It comes from no plugin index, and a plugin runs "
                                f"with your rights"):
        print("Not installed.", file=out)
        return 1
    outcome = install_from(args.source, args.dependencies, out=out)
    for note in outcome.notes:
        print(f"  {note}", file=out)
    record = outcome.record
    needs = ", ".join(f"{name} {version}" for name, version in record.dependencies)
    print(f"{record.id} {record.version} installed" + (f" with {needs}" if needs else "") + ". " + NEXT_START,
          file=out)
    return 0


def install_from(source: str, dependencies: list[str] | tuple[str, ...] = (), *, out: TextIO | None = None) -> Any:
    """*source* -- a wheel or zip, a file or an ``https://`` address -- and the
    wheels of *dependencies*, installed as unreviewed (no index vouched for
    them): the ``store.Outcome``.  Blocking: a thread's, in the box."""
    out = io.StringIO() if out is None else out
    paths = [_fetch(each, out) for each in (source, *dependencies)]
    plugin, needed = paths[0], paths[1:]
    origin = source if "://" in source else f"file:{plugin.resolve()}"
    if plugin.suffix == ".zip":
        if needed:
            raise store.StoreError("a zip brings no dependencies; a wheel can")
        return store.install_zip(plugin, source=origin)
    return store.install_wheels(plugin, needed, source=origin)


def _fetch(source: str, out: TextIO) -> Path:
    """*source* as a file: itself, or what an ``https://`` address gives,
    downloaded into the cache (kept, by the address, for the next time)."""
    if "://" not in source:
        path = Path(source).expanduser()
        if not path.is_file():
            raise store.StoreError(f"{source}: no such file")
        return path
    address = urllib.parse.urlsplit(source)
    if address.scheme != "https":
        raise store.StoreError(f"{source}: only https:// addresses are fetched")
    name = Path(urllib.parse.unquote(address.path)).name
    if not name.endswith((".whl", ".zip")):
        raise store.StoreError(f"{source}: the address does not end in a .whl or .zip file's name")
    from navigator.settings import cache_dir

    folder = cache_dir() / "plugin-downloads" / hashlib.sha256(source.encode()).hexdigest()[:16]
    target = folder / name
    if target.is_file():
        return target
    folder.mkdir(parents=True, exist_ok=True)
    partial = folder / (name + ".part")
    print(f"Fetching {source}", file=out)
    try:
        request = urllib.request.Request(source, headers={"User-Agent": "navigator-plugin-installer"})
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response, partial.open("wb") as file:
            total = 0
            while block := response.read(1 << 16):
                total += len(block)
                if total > MAX_DOWNLOAD:
                    raise store.StoreError(f"{source} is more than {MAX_DOWNLOAD >> 20} MB")
                file.write(block)
    except (OSError, ValueError) as error:
        partial.unlink(missing_ok=True)
        raise store.StoreError(f"{source}: {getattr(error, 'reason', None) or error}") from error
    partial.replace(target)
    return target
