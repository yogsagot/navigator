"""Plugins: code that is not Navigator's, loaded into it.

Not DN's -- DOS Navigator had none.  A plugin is a Python package with a
``plugin.toml`` at its root (:mod:`navigator.lib.plugins.manifest`) whose
``entry`` names a subclass of :class:`navigator.plugin.Plugin`; the loader
makes one, registers what the package holds (components, catalogues, help,
styles, ``.ini`` layers, settings sections, models) and calls its
``register()`` before the first screen, ``start(app)`` once the desktop is up
and ``stop(app)`` on the way out.

**Where they come from**, the first of an id winning: ``plugins/`` beside
``navigator.ini`` (each directory there holding a ``plugin.toml``, the package
itself), the ``--plugin-dev`` directories, then the ``navigator.plugins``
entry-point group (a pip-installed package: ``[project.entry-points."navigator.plugins"]
ID = "package:Class"``, the manifest at the package's root).  Manifests are
read first and nothing is imported for a plugin that is disabled
(``[plugins] disabled``) or written for another API or Navigator.
``--no-plugins`` loads none; so does ``[plugins] enabled = no``
(:func:`configured`).  The section is not one of ``navigator.settings``' typed
ones -- there is no dialog for it -- so the file keeps it as it is written
(``SETTINGS.extras``).

**A plugin that fails never stops Navigator**: an error in loading, in one of
the three steps, or in a hook handler is written to ``errors.log``, said on
the terminal if it happened before the screen was up, and the plugin is left out
from there on (what it registered is taken away); the others run.

**A plugin with markup ships its generated files** (``*_nml.py`` and
``.pyi`` from ``python -m navml build``): Navigator never compiles ``.nml``
when it loads one.

The hooks a plugin can subscribe to are declared in :mod:`navigator.lib.plugins.hooks`.
"""

from __future__ import annotations

import asyncio
import importlib
import importlib.util
import json
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterator, Mapping, Sequence

from navkit.hooks import HOOKS, Handler, Subscription

from navigator.lib.plugins import hooks as _hooks  # noqa: F401 -- declares every hook
from navigator.lib.plugins.manifest import FILE, Manifest, ManifestError

__all__ = ["Host", "Record", "Plugins", "GROUP", "START_TIMEOUT", "configured", "directory"]

#: The entry-point group a pip-installed plugin is named in.
GROUP = "navigator.plugins"
#: Seconds an ``async`` ``start`` or ``stop`` is given before it is abandoned.
START_TIMEOUT = 10.0


def directory() -> Path:
    """``plugins/`` beside ``navigator.ini``."""
    from navigator.settings import config_dir

    return config_dir() / "plugins"


def configured(section: dict[str, str]) -> tuple[bool, tuple[str, ...]]:
    """``(enabled, disabled)`` from a ``[plugins]`` section's raw ``{key:
    text}``: ``enabled = no`` (or ``off``, ``false``, ``0``) loads none, and
    ``disabled`` is a comma-separated list of names to leave out.  Anything
    unreadable counts as the default."""
    off = section.get("enabled", "yes").strip().lower() in ("no", "off", "false", "0")
    names = tuple(name.strip() for name in section.get("disabled", "").split(",") if name.strip())
    return not off, names


@dataclass(frozen=True)
class _Point:
    """An entry point as :func:`installed` keeps it: what ``load()`` needs,
    without :mod:`importlib.metadata` (a hundredth of a second of every start
    to import, and as much again to ask)."""

    name: str
    value: str

    def load(self) -> Any:
        module, _, attribute = self.value.partition(":")
        found = importlib.import_module(module.strip())
        for part in attribute.strip().split(".") if attribute.strip() else ():
            found = getattr(found, part)
        return found


def _stamp() -> list[list[Any]]:
    """What the installed packages are judged by: the modification time of
    each ``site-packages`` / ``dist-packages`` directory on ``sys.path``, where
    every package's ``.dist-info`` is -- an editable install's too.  Installing,
    upgrading or removing one adds or removes that directory, which changes
    it.  The others (the current directory under ``python -m``, the standard
    library) hold no entry points, and would only miss the cache."""
    stamp: list[list[Any]] = []
    for entry in sys.path:
        if os.path.basename(entry.rstrip(os.sep)) not in ("site-packages", "dist-packages"):
            continue
        try:
            stamp.append([entry, os.stat(entry or ".").st_mtime_ns])
        except OSError:
            stamp.append([entry, None])
    return stamp


#: What :func:`installed`'s cache is written as; one of another format is asked again.  2: the points are the
#: ``site-packages`` directories' only (1 took the whole ``sys.path``, the store's plugins' own ``lib/`` among
#: them once loaded -- each then listed twice, the second copy failing).
CACHE_FORMAT = 2


def _site_packages() -> list[str]:
    """The ``site-packages`` / ``dist-packages`` directories on ``sys.path``: where an installed package is."""
    return [entry for entry in sys.path
            if os.path.basename(entry.rstrip(os.sep)) in ("site-packages", "dist-packages")]


def installed(cache: Path | None = None) -> list[_Point]:
    """The ``navigator.plugins`` entry points of the packages installed in Navigator's Python -- its
    ``site-packages``, the directories :func:`_stamp` judges by.  Not those of the plugins Navigator installed
    itself: each has its own ``lib/``, put on ``sys.path`` when it is loaded, whose ``.dist-info`` would
    otherwise be read as a second, pip-installed copy.  With *cache*, read from it while :func:`_stamp` (and
    :data:`CACHE_FORMAT`) is what it was, and asked of :mod:`importlib.metadata` -- and kept there -- when it
    is not."""
    stamp = _stamp()
    if cache is not None:
        try:
            kept = json.loads(cache.read_text(encoding="utf-8"))
            if kept.get("format") == CACHE_FORMAT and kept.get("stamp") == stamp:
                return [_Point(name, value) for name, value in kept["points"]]
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            pass
    import importlib.metadata

    points = []
    seen: set[str] = set()
    for distribution in importlib.metadata.distributions(path=_site_packages()):
        for point in distribution.entry_points:
            if point.group == GROUP and point.name not in seen:
                seen.add(point.name)
                points.append(_Point(point.name, point.value))
    if cache is not None:
        try:
            cache.parent.mkdir(parents=True, exist_ok=True)
            cache.write_text(json.dumps({"format": CACHE_FORMAT, "stamp": stamp,
                                         "points": [[p.name, p.value] for p in points]}),
                             encoding="utf-8")
        except OSError:
            pass  # a cache that cannot be written is asked again next time
    return points


def _plugins_submenu(menu: Any, *, context: bool = False) -> tuple[Any, bool]:
    """*menu*'s *Plugins* submenu, at its end under a line -- the one every
    plugin's entries for *menu* share -- and whether it was made now.  Its
    hotkey is G in the bar's menus and N in a right-click menu, the letters
    free there in English (P is *Process list*'s and *Select group*'s)."""
    from navkit.i18n import tr

    for entry in menu.all_entries():
        if getattr(entry, "plugin_items", False):
            return entry, False
    line = menu.add_line()
    line.plugin_items_line = True
    plugins = menu.add_submenu(tr("Plugi~n~s") if context else tr("Plu~g~ins"))
    plugins.plugin_items = True
    plugins.tooltip = tr("What the installed plugins add here")
    return plugins, True


def _games_submenu(system: Any, game_item: Any) -> Any:
    """≡'s *Games* submenu, made in DN's *Game* item's place the first time a
    plugin adds a game: Navigator's game first, under its own title, the item
    hidden meanwhile."""
    from navkit.i18n import tr

    for entry in system.all_entries():
        if getattr(entry, "game_items", False):
            return entry
    games = system.add_submenu(tr("~G~ames"), after=game_item)
    games.game_items = True
    games.tooltip = tr("Navigator's game, and the games plugins add")
    games.help_topic = getattr(game_item, "help_topic", "")
    games.add_item(tr("Navigator's ~g~ame"), game_item.command, game_item.key)
    game_item.hidden = True
    return games


def _drop_games_submenu(system: Any, game_item: Any) -> None:
    """The *Games* submenu taken away, its last plugin's game gone, and DN's *Game* shown again."""
    for entry in list(system.all_entries()):
        if getattr(entry, "game_items", False):
            system.remove_entry(entry)
    game_item.hidden = False


class _SharedMenu:
    """A right-click menu's *Plugins* submenu as a plugin's ``add`` is given it:
    ``before=``/``after=`` naming an entry not in it (the host's own, from
    before they moved here) is left out instead of refused, and a line is not
    its first entry.  Anything else is the submenu's."""

    def __init__(self, menu: Any) -> None:
        self._menu = menu

    def _anchor(self, anchor: Any) -> Any:
        return anchor if anchor is None or self._menu.entry(anchor) is not None else None

    def add_item(self, text: str, command: Any = None, key: str = "", *, before: Any = None,
                 after: Any = None) -> Any:
        return self._menu.add_item(text, command, key, before=self._anchor(before), after=self._anchor(after))

    def add_submenu(self, text: str, *, before: Any = None, after: Any = None) -> Any:
        return self._menu.add_submenu(text, before=self._anchor(before), after=self._anchor(after))

    def add_line(self, *, before: Any = None, after: Any = None) -> Any:
        entries = self._menu.all_entries()
        if not entries or getattr(entries[-1], "is_line", False) or type(entries[-1]).__name__ == "MenuLine":
            return None
        return self._menu.add_line(before=self._anchor(before), after=self._anchor(after))

    def __getattr__(self, name: str) -> Any:
        return getattr(self._menu, name)


def _drop_plugins_submenu(menu: Any) -> None:
    """*menu*'s *Plugins* submenu and the line over it taken away: its last entry has gone."""
    for entry in list(menu.all_entries()):
        if getattr(entry, "plugin_items", False) or getattr(entry, "plugin_items_line", False):
            menu.remove_entry(entry)


class Host:
    """What a plugin is given: its way into Navigator.

    Everything that can be undone is done through here, so that taking a
    plugin away takes what it did with it."""

    def __init__(self, name: str) -> None:
        self.name = name
        #: The application, once ``start`` is called; None before.
        self.app: Any = None
        self._closers: list[Callable[[], object]] = []
        #: Whether this plugin has pushed an undo record (so its closer drops them).
        self._undoes = False

    def on(self, hook: str, fn: Handler, *, phase: str = "after", priority: int = 0) -> Subscription:
        """*fn* subscribed to *hook*'s *phase* (``navkit.hooks``): ``before``
        may refuse or change the work and exists only for a hook that can be
        vetoed; ``after`` is told it happened.  Lower *priority* runs first."""
        return HOOKS.on(hook, fn, phase=phase, owner=self.name, priority=priority)

    def each_window(self, cls: type, fn: Callable[[Any], Any]) -> None:
        """``fn(window)`` for every window of *cls* on the desktop now -- the
        file manager the shell opened before any plugin started among them --
        and for every one opened later (``window.opened``).  For changing
        Navigator's windows: adding a menu of the window's own (a ``SubMenu``
        child joins the bar while it is active), a key, a child widget.  From
        ``start`` on: the desktop does not exist before.  What *fn* raises
        for a window is reported, and the next still gets it."""
        if self.app is None:
            raise RuntimeError("each_window is for start(): there is no desktop before it")
        for window in list(self.app.shell.desktop.windows()):
            if isinstance(window, cls):
                self._each(fn, window, "each_window")
        self.on("window.opened", lambda call: self._each(fn, call["window"], "each_window")
                if isinstance(call["window"], cls) else None)

    def each_dialog(self, cls: type, fn: Callable[[Any], Any]) -> None:
        """``fn(dialog)`` for every dialog of *cls* about to be shown
        (``dialog.opened``): built, its values in, not yet on the screen -- a
        plugin may change them, or add to it."""
        self.on("dialog.opened", lambda call: self._each(fn, call["dialog"], "each_dialog")
                if isinstance(call["dialog"], cls) else None)

    def _each(self, fn: Callable[[Any], Any], widget: Any, what: str) -> None:
        try:
            fn(widget)
        except Exception as error:
            HOOKS.report(error, f"plugin {self.name}: {what} on {type(widget).__name__}")

    def register_package(self, package: str, *, locales: bool = True) -> None:
        """*package*'s ``.nml`` components findable by name (``navml.register``)
        and, with *locales*, its ``locales/*.toml`` catalogues added to the
        languages (``navkit.i18n.register_package``) when it has any -- under
        Navigator's and the user's: a plugin's catalogue fills in its own
        captions and rewords none that Navigator already translates."""
        import navml
        from navkit import i18n

        navml.register(package)
        if locales:
            module = f"{package}.locales"
            if importlib.util.find_spec(module) is not None:
                i18n.register_package(module, below=True)

    # -- what a plugin adds, each taken away with it -----------------------------------------

    @property
    def slug(self) -> str:
        """The plugin's name in letters, digits and underscores."""
        return re.sub(r"\W", "_", self.name)

    @property
    def prefix(self) -> str:
        """What every name the plugin owns begins with: ``plugin_<slug>``.  One
        rule for all of them -- a settings section, a key table, a window
        kind, a stylesheet, help pages, a column, a decoration, a Markup format,
        a Settings page -- so none can take Navigator's, or another plugin's."""
        return f"plugin_{self.slug}"

    def own(self, name: str = "") -> str:
        """*name* as the plugin owns it: :attr:`prefix`, or ``<prefix>_<name>``.
        A name that is the plugin's already is answered as it is."""
        if not name or name == self.prefix:
            return self.prefix
        return name if name.startswith(self.prefix + "_") else f"{self.prefix}_{name}"

    @property
    def help_prefix(self) -> str:
        """What the plugin's help pages are named under (:attr:`prefix`), so
        ``plugin_<slug>/intro.md#heading`` is a topic id for ``help_topic``."""
        return self.prefix

    def _named(self, name: str, what: str) -> None:
        """``ValueError`` unless *name* is the plugin's own (:meth:`own`)."""
        if name != self.prefix and not name.startswith(self.prefix + "_"):
            raise ValueError(f"plugin {self.name}: a {what} is called {self.prefix} or "
                             f"{self.prefix}_NAME, not {name!r}")

    def register_section(self, cls: Any) -> list[str]:
        """*cls* (a :class:`navigator.settings.Section`) a section of
        ``navigator.ini``, ``SETTINGS.<name>``, read from what the file
        held.  Its ``name`` is :attr:`prefix`, or that and ``_NAME``
        (``plugin_protect``).  The warnings for values that would not parse.
        Not in a setup dialog: see :meth:`register_settings_page`."""
        from navigator import settings

        self._named(cls.name, "settings section")
        warnings = settings.register_section(cls)
        self.on_close(lambda: settings.unregister_section(cls))
        return warnings

    def register_keys(self, cls: type, table: Mapping[str, Any]) -> list[str]:
        """Keys *table* maps to commands, bound on *cls* as well --
        ``host.register_keys(Manager, {"alt+z": Zip})``.  **Fills free keys
        only** (``KeyTableError`` for one taken), and the user's own bindings
        win; not in Options > Key bindings -- see :meth:`register_key_table`
        for keys the user can change."""
        from navkit import commands

        added = commands.add_keys(cls, table, owner=self.name)
        self.on_close(lambda: commands.remove_keys(self.name, cls))
        return added

    def register_key_table(self, title: str, cls: type, name: str = "") -> list[str]:
        """*cls*'s own ``keys`` a section of Options > Key bindings and of
        ``keybindings.ini``, called *title* -- the user can rebind them.  The
        section is :meth:`own` of (*name*); *cls* is at the top of its module.
        The warnings for lines of the file that would not do."""
        from navigator.lib.config import keybindings

        full = self.own(name)
        warnings = keybindings.register_table(full, title, cls)
        self.on_close(lambda: keybindings.unregister_table(full))
        return warnings

    def register_command(self, command: type, handler: Callable[..., Any], *,
                         enables: Callable[..., bool] | None = None,
                         refusal: Callable[..., str] | None = None,
                         checks: Callable[..., bool | None] | None = None) -> None:
        """*handler* -- ``async def handler(app, command)`` -- runs *command*
        for a menu item, a key or the command palette, greyed out as
        ``enables(app, command)`` or a non-empty ``refusal(app, command)`` (its
        reason, a tooltip) say, and ticked as ``checks(app, command)`` says.
        A command a widget handles itself is that widget's, not this."""
        from navkit import commands

        commands.extend(command, handler, enables=enables, refusal=refusal, checks=checks, owner=self.name)
        self.on_close(lambda: commands.unextend(command, self.name))

    def register_widget_command(self, cls: type, command: type, handler: Callable[..., Any], *,
                                enables: Callable[..., bool] | None = None,
                                refusal: Callable[..., str] | None = None,
                                checks: Callable[..., bool | None] | None = None) -> None:
        """Every *cls* -- a widget class, ``FileEditor`` or ``FileViewer`` mostly
        -- runs *command* itself, through ``async def handler(widget, command)``:
        found as the class's own handler would be, from the focus out, so a
        key, a menu item or the command palette reaches the widget it is about.
        Greyed out as ``enables(widget, command)`` or a non-empty
        ``refusal(widget, command)`` (its reason, a tooltip) say, ticked as
        ``checks(widget, command)`` says.  ``ValueError`` when the class has the
        command's handler already (``navkit.commands.extend_class``)."""
        from navkit import commands

        commands.extend_class(cls, command, handler, enables=enables, refusal=refusal, checks=checks,
                              owner=self.name)
        self.on_close(lambda: commands.unextend_class(cls, command, self.name))

    def register_editor_extension(self, name: str, cls: type) -> str:
        """*cls* -- a :class:`navigator.lib.editor.extensions.EditorExtension`
        subclass -- follows every editor text its ``wants`` says yes to: one
        instance a text, told of its edits, typing and saves, its marks
        underlined in the text.  Registered as :meth:`own` of (*name*), which
        is answered and is the class's ``name``."""
        from navigator.lib.editor import extensions

        full = self.own(name)
        extensions.register(full, cls, owner=self.name)
        self.on_close(lambda: extensions.unregister(full))
        return full

    def register_editor_pane(self, name: str, make: Callable[[Any], Any], *,
                             refusal: Callable[[Any], str] | None = None, replaces: str = "") -> str:
        """A pane editor windows can show right of their text, a divider
        between (``navigator.widgets.editor.panes``): ``make(window)`` makes its
        widget the first time a window shows it; ``refusal(editor)`` says why
        it cannot be shown beside that text now ("" when it can).  Shown and
        put away with ``window.toggle_pane(name)`` -- from the plugin's own
        command -- and kept in the edit history and on a saved desktop.
        *replaces*: an older name saved records may carry for it.  The pane's
        name, :meth:`own` of (*name*)."""
        from navigator.widgets.editor import panes

        full = self.own(name)
        panes.register_pane(full, make, refusal=refusal, replaces=replaces, owner=self.name)
        self.on_close(lambda: panes.unregister_pane(full))
        return full

    def add_editor_option(self, make: Callable[[Any], Any]) -> None:
        """``make(editor) -> navml OptionItem | None``: an item on every editor
        window's option strip, after the editor's own switches, asked for when
        the window is made."""
        from navigator.widgets.editor import option_items

        entry = option_items.add_editor_option(make, owner=self.name)
        self.on_close(lambda: option_items.remove_editor_option(entry))

    def register_window_kind(self, name: str, cls: type, save: Callable[[Any], dict[str, Any] | None],
                             make: Callable[[Any, dict[str, Any]], Any]) -> None:
        """Windows of *cls* are kept on the saved desktop and made again with
        the desktop: ``save(window) -> dict | None`` (JSON values),
        ``make(desktop, state) -> Window | None`` (not yet on the desktop; may be
        ``async``).  Only a window none of Navigator's own kinds is.  The kind
        is :meth:`own` of (*name*).  Call it in ``register``, which runs before
        the desktop is restored."""
        from navigator.lib.config import desktop_state

        kind = self.own(name)
        desktop_state.register_kind(kind, cls, save, make, owner=self.name)
        self.on_close(lambda: desktop_state.unregister_kind(kind))

    def register_stylesheet(self, name: str, source: Any) -> None:
        """A ``.nss`` -- a ``Path`` to read, or the text -- loaded with the
        theme, under the user's palette.  Call it in ``register``: a scheme
        already made is not made again."""
        from navigator.lib.appearance import scheme

        key = self.own(name)
        scheme.register_sheet(key, source)
        self.on_close(lambda: scheme.unregister_sheet(key))

    def register_help(self, base: Any, *, title: str = "") -> str:
        """Help pages from *base* (a ``Path``, or ``importlib.resources.files(pkg) /
        "docs"``): a directory per language, as ``docs/`` has, English the
        fallback.  Its ``README.md`` is listed under *Plugins* on F1's contents
        page, called *title* (the plugin's name, by default its id).  The
        prefix they are named under, :attr:`help_prefix`."""
        from navigator.lib.help import pages

        pages.register_root(self.help_prefix, base, title or self.name)
        self.on_close(lambda: pages.unregister_root(self.help_prefix))
        return self.help_prefix

    # -- what a plugin adds to the domains: drives, archives, F3, panels, ini data ----------

    def register_scheme(self, scheme: str, module: Any, *, sign: str = "", name: str = "", hint: str = "",
                        as_written: bool = False, caption: str = "", connect: Callable[..., Any] | None = None,
                        edit: Callable[..., Any] | None = None, shell: Callable[[Any], list[str]] | None = None,
                        manager: bool = False, closes: Callable[[int], bool] | None = None,
                        live: Callable[[], list[Any]] | None = None, form: Any = None) -> None:
        """``scheme://`` places are connections made by *module* (its name, or
        the module: ``available() -> str | None`` and ``connect(site, answers) ->
        Drive``).  The scheme is global (``ValueError`` for one in use).

        With a *caption* it is listed where Navigator's protocols are: Utilities
        > *Link* and the Alt+F1 box's *Link* (*New ... link*), and Saved links'
        *Add*.  Choosing it runs ``async connect(shell, panel) -> bool`` -- which
        asks what it needs and goes there through ``shell.go_remote(panel,
        Location(Site(...), path))`` -- or, with *manager* and no *connect*, a
        link manager of Navigator's for the scheme (host, login, port,
        directory) whose saved links are its own.  ``async edit(app, entry) ->
        profiles.Entry | None`` is the plugin's box for a saved link, *entry*
        None for a new one; without it the generic box edits it.
        ``shell(location) -> argv`` (with *manager*, which picks the place)
        lists it under Utilities > *Remote shell* too; ``closes(exit_code) ->
        bool`` says whether that shell's window closes when it ends so (else
        unless 255, ``ssh``'s failure).  ``live() -> [(caption,
        profiles.Entry)]``, with *manager*, run on a thread, lists what is
        there to connect to now under the saved links, as Docker's running
        containers are.  *form*, with *manager*, a
        ``navigator.lib.drives.sessions.LinkForm``: how the generic boxes read
        its lines -- a TLS box choosing between it and a *plain* scheme, the
        lines' captions, the host to start from, the password's question.
        See :func:`navigator.lib.drives.sessions.register_scheme`."""
        from navigator.lib.drives import sessions

        sessions.register_scheme(scheme, getattr(module, "__name__", module), sign=sign, name=name, hint=hint,
                                 as_written=as_written, caption=caption, connect=connect, owner=self.name,
                                 edit=edit, shell=shell, manager=manager, closes=closes, live=live,
                                 form=form)
        self.on_close(lambda: sessions.unregister_scheme(scheme))

    def register_archive_reader(self, kind: str, sniff: Callable[[Any, bytes], bool],
                                open: Callable[[Any, Any], Any], *, masks: str = "") -> None:
        """Enter on a file *sniff(path, first 512 bytes)* says is *kind* goes
        inside it, as ``open(path, job)`` lists it (a
        ``navigator.lib.drives.members.ListedArchive``), read-only.  *masks*
        (``*.foo;*.bar``) make such names archives in the panel's colours.
        Asked before Navigator's own readers.  *kind* is global."""
        from navigator.lib.drives import archive

        archive.register_reader(kind, sniff, open, masks=masks, owner=self.name)
        self.on_close(lambda: archive.unregister_reader(kind))

    def register_viewer(self, masks: str, open: Callable[[Any, Any], Any]) -> None:
        """F3 on a name matching *masks* goes to ``async def open(manager,
        place) -> bool`` first -- *place* a ``Location``, on any drive; False
        passes the file on.  Not for Alt+F3's plain viewer nor an asked-for mode."""
        from navigator.lib.viewer import registry

        kind = registry.register_viewer(masks, open, owner=self.name)
        self.on_close(lambda: registry.unregister_viewer(kind))

    def register_opener(self, masks: str, open: Callable[[Any, Any], Any]) -> None:
        """Enter on a file on the disk whose name matches *masks* goes to
        ``async def open(manager, path) -> bool`` first -- before ``extensions.ini``
        and the desktop; False passes it on.  It comes before the user's own
        associations, so gate it with a setting of the plugin's."""
        from navigator.lib.config import openers

        opener = openers.register_opener(masks, open, owner=self.name)
        self.on_close(lambda: openers.unregister_opener(opener))

    def register_markup_format(self, name: str, masks: str, render: Callable[..., Any], *, label: str,
                               short: str = "", limit: int = 0) -> str:
        """Markup view renders names matching *masks*, when none of Navigator's
        formats takes them, with ``render(data, width, *, codec, unicode)`` (on a
        thread) into a ``navigator.lib.viewer.layout.Layout``; *label* names it in
        the mark.  *limit*: the largest file rendered, in bytes (0: the text
        formats' 4 MiB).  The format's name, :meth:`own` of (*name*)."""
        from navigator.lib.viewer import registry

        full = self.own(name)
        registry.register_markup_format(full, masks, render, label=label, short=short, owner=self.name, limit=limit)
        self.on_close(lambda: registry.unregister_markup_format(full))
        return full

    def register_models(self, *models: type) -> None:
        """*models* (``navkit.database.Model`` classes) the plugin's: each
        table named :attr:`prefix` ``_...`` -- ``ValueError`` for another, so a
        plugin cannot write Navigator's tables or another plugin's.  Nothing
        else is needed: a model's table is made, and migrated when its fields
        change, the first time it is used.  :class:`navigator.plugin.Plugin`'s
        ``models`` are registered through here."""
        from navkit.database import Model

        for model in models:
            if not (isinstance(model, type) and issubclass(model, Model)):
                raise TypeError(f"plugin {self.name}: {model!r} is not a navkit.database.Model")
            table = getattr(model, "__table__", "")
            if not table.startswith(self.prefix + "_"):
                raise ValueError(f"plugin {self.name}: model {model.__name__}'s table is called "
                                 f"{self.prefix}_NAME, not {table!r}")

    def push_undo(self, entry: Any) -> None:
        """*entry* -- a ``navigator.lib.file_ops.undo.PluginEntry`` whose
        ``owner`` is this plugin's name -- on File > Undo's history, newest:
        Ctrl+Z asks its ``question()`` and awaits its ``undo``.  The plugin's
        records leave the history when it stops."""
        from navigator.lib.file_ops.undo import UNDO

        if getattr(entry, "owner", None) != self.name:
            raise ValueError(f"plugin {self.name}: an undo record's owner is {self.name!r}")
        UNDO.push(entry)
        if not self._undoes:
            self._undoes = True
            self.on_close(lambda: UNDO.drop_owner(self.name))

    def add_config_layer(self, file_name: str, source: Any) -> None:
        """Sections for ``extensions.ini``, ``viewers.ini``, ``editors.ini``,
        ``quickrun.ini``, ``highlight.ini``, ``macros.ini`` (the editor's, by
        name: the user's own of a name win) or a plugin's own
        (:meth:`register_config_file`, ``lsp.ini``) -- *source* the text or a
        ``Path`` -- read **after** the user's own, so the user's always win.  Call
        it in ``register``: a lexer or server already looked up is not looked up again."""
        from navigator.lib.config import associations

        associations.add_layer(file_name, source, self.name)
        self.on_close(lambda: associations.remove_layers(self.name))

    def register_config_file(self, file_name: str, template: str | Path, *, layerable: bool = True) -> Path:
        """A file of the plugin's own beside ``navigator.ini`` -- named as the
        user knows it (``lsp.ini``), not :meth:`own`'s way, since it is the
        user's to edit -- written from *template* (its text, or a ``Path`` to
        it) now if it is not there, and again whenever it has gone and is edited
        (``Shell.edit_associations``).  *layerable*: other plugins may add
        sections after the user's (:meth:`add_config_layer`).  The plugin reads
        it itself: ``associations.path_of(file_name)`` and, for its layers,
        ``associations.layer_texts(file_name)``.  Answers where it is; when the
        plugin stops, the file stays."""
        from navigator.lib.config import associations

        text = template.read_text(encoding="utf-8") if isinstance(template, Path) else template
        associations.register_file(file_name, text, layerable=layerable)
        self.on_close(lambda: associations.unregister_file(file_name))
        try:
            associations.seed(file_name)
        except OSError as error:
            HOOKS.report(error, f"plugin {self.name}: writing {file_name}")
        return associations.path_of(file_name)

    def register_panel_column(self, key: str, heading: str, width: int, text: Callable[[Any], str], *,
                              description: str = "", default: bool = True, caption: str = "") -> str:
        """A column in every panel's detailed view: ``text(entry)`` for a
        ``DirEntry``, quick, on the loop (what an annotator put in
        ``entry.extra`` is there to read).  Listed in *Columns Setup* (as
        *caption*, its ``~hotkey~`` the plugin's, else *heading*), shown unless
        unticked there -- or, with *default* False, hidden until ticked; the
        choice is kept per panel and directory as Navigator's columns' are.
        Dropped first when the panel is narrow.  To sort by it,
        :meth:`register_panel_sort` with ``column=``.  The column's key,
        :meth:`own` of (*key*)."""
        from navigator.lib.appearance import panel_extras

        full = self.own(key)
        panel_extras.register_column(full, heading, width, text, description=description, owner=self.name,
                                     default=default, caption=caption)
        self.on_close(lambda: panel_extras.unregister_column(full))
        return full

    def register_panel_sort(self, name: str, caption: str, key: Callable[[Any], Any], *,
                            column: str = "") -> str:
        """An order the panels can be sorted in: ``key(entry)`` -- quick, on the
        reading thread and the loop -- each entry's value, None last, names
        breaking ties.  Alt+B lists it as *caption*; with *column* (a key
        :meth:`register_panel_column` returned), a click on that column's
        title sorts by it.  A panel sorted by it keeps the order while the
        plugin is away, listing by name meanwhile.  The mode, :meth:`own` of
        (*name*)."""
        from navigator.lib.appearance import panel_extras

        mode = self.own(name)
        panel_extras.register_sort(mode, caption, key, column=column, owner=self.name)
        self.on_close(lambda: panel_extras.unregister_sort(mode))
        return mode

    def register_panel_annotator(self, name: str, annotate: Callable[[Any, list[Any]], None], *,
                                 needs: tuple[str, ...] | list[str] = ()) -> str:
        """``annotate(location, entries)``, run on the thread that read a
        panel's directory -- every drive's, and a *Find:* listing's (then
        *location* is None and each entry's ``directory`` says where it is)
        -- before the panel shows it: put what the plugin knows of each entry
        in ``entry.extra`` (``entry.extra = entry.extra or {}``) under the
        plugin's own key, for its columns and orders.  It holds up the listing:
        keep it to what the file system answers quickly; for slow data keep a
        cache of your own and call :meth:`request_repaint`.  *needs*: the
        column keys and sort modes (what :meth:`register_panel_column` and
        :meth:`register_panel_sort` returned) its data is for -- it then runs
        only for a panel showing one of them or sorted by one, so an annotator
        that opens each file costs nothing where nobody looks.  Its key,
        :meth:`own` of (*name*)."""
        from navigator.lib.appearance import panel_extras

        full = self.own(name)
        panel_extras.register_annotator(full, annotate, owner=self.name, needs=needs)
        self.on_close(lambda: panel_extras.unregister_annotator(full))
        return full

    def request_repaint(self) -> None:
        """The panels painted again -- for data the plugin keeps itself and has
        just updated (from the loop)."""
        from navigator.lib.appearance import panel_extras

        panel_extras.request_repaint()

    def register_panel_decoration(self, key: str, mark: Callable[[Any, Any], tuple[str, str] | None], *,
                                  when: Callable[[Any], bool] | None = None) -> str:
        """One cell at the end of every name in a panel where ``when(panel)`` is
        true: ``mark(panel, entry) -> (character, class) | None``, painted in
        the ``Panel::mark`` part with that class (the git plugin's status
        letters, the vcs plugin's, the tags plugin's mark).  The key, :meth:`own`
        of (*key*)."""
        from navigator.lib.appearance import panel_extras

        full = self.own(key)
        panel_extras.register_decoration(full, mark, when=when, owner=self.name)
        self.on_close(lambda: panel_extras.unregister_decoration(full))
        return full

    def register_panel_title(self, key: str, text: Callable[[Any], str], *,
                             tooltip: Callable[[Any], list[str]] | None = None) -> str:
        """A piece of every panel's title after its path: ``text(panel) -> str``
        (``""`` where it has nothing, as the git plugin's branch outside a work
        tree), dropped before the path would be cut under a dozen cells to keep
        it; and ``tooltip(panel) -> [line, ...]`` added to the title's tooltip.
        Painted from the loop: keep both to what the plugin already knows (its
        own cache, filled on a thread, then :meth:`request_repaint`).  The key,
        :meth:`own` of (*key*)."""
        from navigator.lib.appearance import panel_extras

        full = self.own(key)
        panel_extras.register_title(full, text, tooltip=tooltip, owner=self.name)
        self.on_close(lambda: panel_extras.unregister_title(full))
        return full

    # -- popups and the Settings dialog (step 5) --------------------------------------------

    def contribute_context_menu(self, host: type, add: Callable[[Any, Any], None], *,
                                in_place: bool = False) -> None:
        """Every right-click menu of a *host* (a widget class: ``Panel``,
        ``FileEditor``, ``FileViewer``...) gets what ``add(host, menu)`` adds with
        ``menu.add_item(caption, Command, before=/after=)`` -- after the host built
        its own, and taken out again when the box closes.  The command runs
        from the host, as the host's own items do.

        *menu* is the box's *Plugins* submenu, not the box itself: every plugin's
        items share it, at the end of the host's own, and it is shown only when
        some plugin has an item for what was clicked -- plugins do not litter
        the menu (``PLUGINS.md``).  *in_place*: the box itself, for entries
        that belong among the host's own (anchored with ``before=``/``after=``
        on one of them), as a feature moved out of Navigator keeps its place."""
        from navml.widgets.menu.context_menu.context_menu import contribute, withdraw

        if in_place:
            placed = contribute(host, add, owner=self.name)
            self.on_close(lambda: withdraw(placed))
            return

        def into_plugins(target: Any, menu: Any) -> None:
            plugins, made = _plugins_submenu(menu, context=True)
            try:
                add(target, _SharedMenu(plugins))
            finally:
                if made and not plugins.all_entries():
                    _drop_plugins_submenu(menu)

        found = contribute(host, into_plugins, owner=self.name)
        self.on_close(lambda: withdraw(found))

    def register_places(self, provider: Callable[[], list[tuple[str, str]]]) -> None:
        """``provider() -> [(caption, place)]``, asked on a thread each time the
        Alt+F1/Alt+F2 box opens: places listed above its *Link*, a directory's
        path or a ``scheme://`` URL, gone to as a bookmark is."""
        from navigator.lib.config import bookmarks

        bookmarks.register_places(provider, owner=self.name)
        self.on_close(lambda: bookmarks.unregister_places(provider))

    def add_user_menu(self, source: Any) -> None:
        """Items for F2's user menu in ``menu.ini``'s format -- the text, or a
        ``Path`` -- after the file's own, under a line."""
        from navigator.lib.config import usermenu

        usermenu.add_layer(source, owner=self.name)
        self.on_close(lambda: usermenu.remove_layers(self.name))

    def register_settings_page(self, id: str, make: Callable[[], Any], sections: Any) -> str:
        """A page after Navigator's in Options > Settings: ``make()`` builds it
        each time the dialog opens (a ``SettingsPage``: ``title`` the tab's
        caption, keyed controls, ``accept()``), answering for *sections* --
        the plugin's own (:meth:`register_section`).  OK saves those as it saves
        Navigator's.  The id, :meth:`own` of (*id*); ``app.shell.settings(tab=id)``
        opens on it."""
        from navigator.widgets.setup import added_pages

        full = self.own(id)
        added_pages.register_page(full, make, tuple([sections] if isinstance(sections, str) else sections),
                                  owner=self.name)
        self.on_close(lambda: added_pages.unregister_page(full))
        return full

    def add_menu_item(self, menu: Any, text: str, command: Any = None, key: str = "", *,
                      before: Any = None, after: Any = None, in_place: bool = False) -> Any:
        """``menu.add_item(...)`` (a submenu found as ``app.shell.menu.utilities``,
        or one of the plugin's own), the item taken out again when the plugin goes.

        **One of the menu bar's own menus is not added to**: the item goes into
        that menu's *Plugins* submenu, made the first time a plugin adds to it
        and taken away with its last item -- so ``Utilities`` gains one entry
        however many plugins are installed.  A game goes to ≡ > *Games*
        (:meth:`add_game`).  A submenu deeper down (``file_rename_tools``) is
        added to as it is.

        *in_place* adds to a bar's menu itself, at *before*/*after*: for a
        feature that was Navigator's own before it became a plugin and keeps
        its place there (Disk > *Directory sizes*), not for a new one."""
        home = self._home(menu, in_place)
        return self._added(home, home.add_item(text, command, key, before=before, after=after))

    def add_menu_submenu(self, menu: Any, text: str, *, before: Any = None, after: Any = None,
                         in_place: bool = False) -> Any:
        """``menu.add_submenu(...)``, taken out again when the plugin goes; in the
        *Plugins* submenu of one of the bar's menus, or *in_place*, as
        :meth:`add_menu_item`."""
        home = self._home(menu, in_place)
        return self._added(home, home.add_submenu(text, before=before, after=after))

    def add_menu_line(self, menu: Any, *, before: Any = None, after: Any = None,
                      in_place: bool = False) -> Any:
        """``menu.add_line(...)``, taken out again when the plugin goes; in the
        *Plugins* submenu of one of the bar's menus, or *in_place*, as
        :meth:`add_menu_item`."""
        home = self._home(menu, in_place)
        return self._added(home, home.add_line(before=before, after=after))

    def add_game(self, text: str, command: Any = None, key: str = "") -> Any:
        """A game on ≡ > *Games*, after Navigator's own and the other plugins'
        games; taken out again when the plugin goes.  ≡ has DN's *Game* alone
        until a plugin adds one: then a *Games* submenu takes its place, holding
        it first, and *Game* is back when the last plugin's game goes.  Call it
        from ``start``: the menu is the application's."""
        menu = self.app.shell.menu
        games = _games_submenu(menu.system, menu.game_item)
        entry = games.add_item(text, command, key)

        def remove() -> None:
            if entry.parent is games:
                games.remove_entry(entry)
            if len(games.all_entries()) <= 1 and games.parent is not None:
                _drop_games_submenu(menu.system, menu.game_item)

        self.on_close(remove)
        return entry

    def _home(self, menu: Any, in_place: bool = False) -> Any:
        """Where an entry for *menu* goes: one of the menu bar's own menus gives
        its *Plugins* submenu, anything else -- or *in_place* -- is itself."""
        from navml.widgets.menu.menu_bar.menu_bar import MenuBar

        if in_place:
            return menu
        if isinstance(getattr(menu, "parent", None), MenuBar) and not getattr(menu, "plugin_items", False):
            return _plugins_submenu(menu)[0]
        return menu

    def _added(self, menu: Any, entry: Any) -> Any:
        def remove() -> None:
            if entry.parent is menu:
                menu.remove_entry(entry)
            if getattr(menu, "plugin_items", False) and not menu.all_entries() and menu.parent is not None:
                _drop_plugins_submenu(menu.parent)

        self.on_close(remove)
        return entry

    def on_close(self, undo: Callable[[], object]) -> None:
        """*undo* called when the plugin is taken away -- after ``stop``, or
        when it failed -- last registered first.  For what a plugin adds that
        the host does not know how to remove."""
        self._closers.append(undo)

    def close(self) -> list[BaseException]:
        """Take away what the plugin subscribed and registered; what failed."""
        HOOKS.remove_owner(self.name)
        failures: list[BaseException] = []
        while self._closers:
            try:
                self._closers.pop()()
            except Exception as error:
                failures.append(error)
        return failures


@dataclass
class Record:
    """One plugin found, and how far it got."""

    name: str
    #: Where it came from: ``entry point NAME`` or its directory.
    source: str
    #: ``found`` -> ``registered`` -> ``started`` -> ``stopped``; or ``failed``,
    #: ``disabled`` (named in ``[plugins] disabled``) or ``incompatible`` (its
    #: ``api`` or ``navigator`` range): those two never imported.
    state: str = "found"
    #: Its ``plugin.toml``, once read.
    manifest: Manifest | None = None
    #: The module ``entry`` names, once imported.
    module: Any = None
    #: The :class:`navigator.plugin.Plugin` the loader made.
    instance: Any = None
    #: Why it failed or was left out, one line.
    error: str = ""
    #: The directory to put on ``sys.path`` for it (a ``plugins/`` directory); None
    #: for an installed package, importable already.
    path_entry: str | None = None
    #: An entry point's own ``value``, checked against the manifest.
    point: Any = None
    host: Host = field(init=False)

    def __post_init__(self) -> None:
        self.host = Host(self.name)


def _line(error: BaseException) -> str:
    return f"{type(error).__name__}: {error}".replace("\n", " ")


def _point_manifest(point: Any) -> Path:
    """Where an entry point's ``plugin.toml`` is: the root of the top-level
    package its value names, found without importing it (``find_spec`` of a
    top-level name runs nothing).  ``ManifestError`` when there is none."""
    top = str(point.value).partition(":")[0].strip().split(".")[0]
    try:
        spec = importlib.util.find_spec(top)
    except (ImportError, ValueError) as error:
        raise ManifestError(f"entry point {point.name}: {top}: {error}") from error
    places = list(spec.submodule_search_locations or ()) if spec is not None else []
    if not places:
        raise ManifestError(f"entry point {point.name}: {top} is not an installed package")
    for place in places:
        candidate = Path(place) / FILE
        if candidate.is_file():
            return candidate
    raise ManifestError(f"entry point {point.name}: {top} has no {FILE}")


def _fresh(top: str, where: Path) -> None:
    """Forget an imported *top* package that is not the one at *where* -- a
    plugin of the same name from another directory (a test's, a developer's)
    -- so the one asked for is imported, not the one cached."""
    module = sys.modules.get(top)
    if module is None:
        return
    locations = [Path(place).resolve() for place in getattr(module, "__path__", ()) or ()]
    if where.resolve() in locations:
        return
    for name in [name for name in sys.modules if name == top or name.startswith(top + ".")]:
        del sys.modules[name]
    importlib.invalidate_caches()


class Plugins:
    """The plugins of one run, in the order they are loaded: the directories'
    (``plugins/`` beside ``navigator.ini``, then ``--plugin-dev`` ones) by name,
    then the entry points' by name.  The first of an id wins."""

    def __init__(self, items: list[Record] | None = None) -> None:
        self.items: list[Record] = list(items or [])
        #: What went wrong, as lines for the terminal.
        self.problems: list[str] = []

    def __iter__(self) -> Iterator[Record]:
        return iter(self.items)

    def __len__(self) -> int:
        return len(self.items)

    def get(self, name: str) -> Record | None:
        """The plugin called *name*, or None."""
        return next((plugin for plugin in self.items if plugin.name == name), None)

    @property
    def names(self) -> list[str]:
        """Every plugin's name, in load order."""
        return [plugin.name for plugin in self.items]

    # -- finding -----------------------------------------------------------------------------

    @classmethod
    def discover(cls, *, folder: Path | None = None, folders: Sequence[Path] = (), disabled: tuple[str, ...] = (),
                 entry_points: list[Any] | None = None, cache: Path | None = None,
                 version: str | None = None, store: Sequence[Any] = ()) -> Plugins:
        """The plugins there are, each's ``plugin.toml`` read and nothing
        imported: *folder*'s (:func:`directory` unless given), then each of
        *folders* (``--plugin-dev``), then *store*'s (``store.active()``: what
        Navigator installed), then *entry_points* (the group's when not
        given: :func:`installed`, kept in *cache* between starts).  A plugin
        named in *disabled*, or written for another API or Navigator
        (*version*, this one's unless given), is listed and left out."""
        from navigator.lib.plugins.manifest import compatible, read

        found = cls()
        seen: dict[str, str] = {}

        def add(record: Record, manifest_path: Path) -> None:
            try:
                manifest = read(manifest_path)
            except ManifestError as error:
                record.state, record.error = "failed", str(error)
                found.problems.append(f"plugin {record.name}: {error}; it is left out")
                found.items.append(record)
                return
            record.manifest = manifest
            if manifest.id in seen:
                found.problems.append(f"plugin {manifest.id}: {record.source} is left out, "
                                      f"{seen[manifest.id]} has the id")
                return
            seen[manifest.id] = record.source
            record.name, record.host = manifest.id, Host(manifest.id)
            if manifest.id in disabled:
                record.state = "disabled"
            else:
                why = compatible(manifest, version)
                if why:
                    record.state, record.error = "incompatible", why
                    found.problems.append(f"plugin {manifest.id}: {why}; it is left out")
            found.items.append(record)

        for place in [directory() if folder is None else folder, *folders]:
            try:
                paths = sorted(place.iterdir()) if place.is_dir() else []
            except OSError as error:
                found.problems.append(f"plugins: {place}: {error.strerror or error}")
                continue
            for path in paths:
                if path.name.startswith((".", "_")):
                    continue
                if path.is_dir() and (path / FILE).is_file():
                    record = Record(path.name, str(path), path_entry=str(place))
                    add(record, path / FILE)
                    if record.manifest is not None and record.manifest.package != path.name:
                        record.state = "failed"
                        record.error = f"its entry {record.manifest.entry} is not in {path.name}/"
                        found.problems.append(f"plugin {record.name}: {record.error}; it is left out")
                elif (path.suffix == ".py" and path.is_file()) or (path / "__init__.py").is_file():
                    # A plugin of the first preparation step: a module with functions.
                    found.problems.append(f"plugins: {path} has no {FILE}; a plugin is a package with "
                                          f"one now (PLUGINS.md), so it is left out")
        for each in store:
            record = Record(each.id, f"installed {each.id} {each.version} ({each.source})",
                            path_entry=str(each.lib))
            add(record, each.manifest_path)
            if record.manifest is not None and (record.manifest.id != each.id
                                                or record.manifest.package != each.package):
                record.state = "failed"
                record.error = f"its plugin.toml is not the one installed as {each.id} ({each.package})"
                found.problems.append(f"plugin {record.name}: {record.error}; it is left out")
        points = installed(cache) if entry_points is None else entry_points
        for point in sorted(points, key=lambda each: each.name):
            record = Record(point.name, f"entry point {point.name} = {point.value}", point=point)
            if point.name in seen:
                # Taken before its package is even looked for: one that cannot be found must not stand beside
                # the plugin that has the id, as a second, failed one.
                found.problems.append(f"plugin {point.name}: {record.source} is left out, "
                                      f"{seen[point.name]} has the id")
                continue
            try:
                where = _point_manifest(point)
            except ManifestError as error:
                record.state, record.error = "failed", str(error)
                found.problems.append(f"plugin {point.name}: {error}; it is left out")
                found.items.append(record)
                continue
            add(record, where)
            if record.manifest is not None and record.manifest.id != point.name and any(each is record for each in found.items):
                record.state = "failed"
                record.error = f"the entry point is named {point.name}, the manifest's id is {record.manifest.id}"
                found.problems.append(f"plugin {record.name}: {record.error}; it is left out")
        return found

    # -- the three steps ---------------------------------------------------------------------

    def register(self) -> None:
        """Import each plugin, make its :class:`navigator.plugin.Plugin`,
        register what its package holds and call its ``register()``."""
        for record in self.items:
            if record.state != "found":
                continue
            try:
                record.module, record.instance = self._import(record)
                _assets(record)
                record.instance.register()
                record.state = "registered"
            except Exception as error:
                self._fail(record, "loading", error)

    def _import(self, record: Record) -> tuple[Any, Any]:
        from navigator.plugin import Plugin

        manifest = record.manifest
        assert manifest is not None and manifest.root is not None
        if record.path_entry is not None:
            _fresh(manifest.package, manifest.root)
            if record.path_entry not in sys.path:
                # Last, so a plugin's name never hides a module Navigator imports.
                sys.path.append(record.path_entry)
                importlib.invalidate_caches()
        module = importlib.import_module(manifest.module)
        found: Any = module
        for part in manifest.entry.partition(":")[2].split("."):
            found = getattr(found, part)
        if not (isinstance(found, type) and issubclass(found, Plugin)):
            raise TypeError(f"{manifest.entry} is not a navigator.plugin.Plugin subclass")
        return module, found(manifest, record.host)

    async def start(self, app: Any) -> None:
        """Every registered plugin's ``start(app)``, in turn."""
        for record in self.items:
            if record.state != "registered":
                continue
            record.host.app = app
            try:
                await _call(record.instance.start, app)
                record.state = "started"
            except Exception as error:
                self._fail(record, "starting", error)

    async def stop(self, app: Any) -> None:
        """Every started plugin's ``stop(app)``, last started first, then
        what it subscribed is taken away.  Each is stopped whatever the one
        before did."""
        for record in reversed(self.items):
            if record.state not in ("started", "registered"):
                continue
            try:
                if record.state == "started":
                    await _call(record.instance.stop, app)
            except Exception as error:
                self._fail(record, "stopping", error)
            else:
                record.state = "stopped"
            self._close(record)

    def _close(self, record: Record) -> None:
        for error in record.host.close():
            self._log(error, f"plugin {record.name}: taking it away")

    def _fail(self, record: Record, what: str, error: BaseException) -> None:
        record.state = "failed"
        record.error = f"{what}: {_line(error)}"
        self._log(error, f"plugin {record.name}: {what}")
        self.problems.append(f"plugin {record.name}: {record.error}; it is left out (see errors.log)")
        self._close(record)

    @staticmethod
    def _log(error: BaseException, context: str) -> None:
        from navigator.lib.system import errorlog

        errorlog.append(error, context)


def _assets(record: Record) -> None:
    """What *record*'s package holds, registered by where it is: its
    components and catalogues, ``docs/``, ``styles/*.nss``, ``layers/*.ini``,
    then its class's ``sections`` and ``models``."""
    manifest, host, plugin = record.manifest, record.host, record.instance
    assert manifest is not None and manifest.root is not None
    root = manifest.root
    host.register_package(manifest.package)
    if (root / "docs").is_dir():
        host.register_help(root / "docs", title=manifest.name)
    for sheet in sorted((root / "styles").glob("*.nss")) if (root / "styles").is_dir() else ():
        host.register_stylesheet(host.own(sheet.stem), sheet)
    for layer in sorted((root / "layers").glob("*.ini")) if (root / "layers").is_dir() else ():
        host.add_config_layer(layer.name, layer)
    for section in type(plugin).sections:
        host.register_section(section)
    if type(plugin).models:
        host.register_models(*type(plugin).models)


async def _call(function: Callable[[Any], Any] | None, app: Any) -> None:
    """*function*(*app*), awaited when it is ``async``, within :data:`START_TIMEOUT`."""
    if function is None:
        return
    result = function(app)
    if asyncio.iscoroutine(result) or isinstance(result, asyncio.Future):
        await asyncio.wait_for(result, START_TIMEOUT)
