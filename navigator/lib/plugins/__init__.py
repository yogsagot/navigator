"""Plugins: code that is not Navigator's, loaded into it.

Not DN's -- DOS Navigator had none.  A plugin is a Python module or package
with up to three functions, each optional:

``register(host)``
    Called once at start, before the first screen exists, with the
    plugin's :class:`Host`.  Subscribe to hooks, add catalogues; nothing of the
    application is built yet.
``start(app)``
    Called once the desktop is up (``Navigator.on_start``), sync or ``async``:
    the menu, the desktop and the panels exist, and a plugin adds its menu
    items, commands and windows here.
``stop(app)``
    Called first on the way out (``Navigator.on_stop``), sync or ``async``,
    while the desktop is still there.  The plugin's hooks are taken away after.

**Where they come from**: the ``navigator.plugins`` entry-point group (a
pip-installed package: ``[project.entry-points."navigator.plugins"] name =
"package"``), and ``plugins/`` beside ``navigator.ini`` -- each ``name.py`` or
``name/__init__.py`` there, imported as ``navigator_plugins.name`` so that a
package's own relative imports and ``navml.register`` work.  ``--no-plugins``
loads none; so does ``enabled = no`` in a ``[plugins]`` section of
``navigator.ini``, and ``disabled = name, name`` leaves some out (:func:`configured`).
The section is not one of ``navigator.settings``' typed ones -- there is no
dialog for it -- so the file keeps it as it is written (``SETTINGS.extras``).

**A plugin that fails never stops Navigator**: an error in loading, in one of
the three functions, or in a hook handler is written to ``errors.log``, said on
the terminal if it happened before the screen was up, and the plugin is left out
from there on (its hooks are taken away); the others run.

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
import types
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterator, Mapping

from navkit.hooks import HOOKS, Handler, Subscription

from navigator.lib.plugins import hooks as _hooks  # noqa: F401 -- declares every hook

__all__ = ["Host", "Plugin", "Plugins", "GROUP", "PACKAGE", "START_TIMEOUT", "configured", "directory"]

#: The entry-point group a pip-installed plugin is named in.
GROUP = "navigator.plugins"
#: The package a plugin from ``plugins/`` beside ``navigator.ini`` is imported under.
PACKAGE = "navigator_plugins"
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


def installed(cache: Path | None = None) -> list[_Point]:
    """The ``navigator.plugins`` entry points of the installed packages.
    With *cache*, read from it while :func:`_stamp` is what it was, and
    asked of :mod:`importlib.metadata` -- and kept there -- when it is not."""
    stamp = _stamp()
    if cache is not None:
        try:
            kept = json.loads(cache.read_text(encoding="utf-8"))
            if kept.get("stamp") == stamp:
                return [_Point(name, value) for name, value in kept["points"]]
        except (OSError, ValueError, KeyError, TypeError):
            pass
    import importlib.metadata

    points = [_Point(point.name, point.value) for point in importlib.metadata.entry_points(group=GROUP)]
    if cache is not None:
        try:
            cache.parent.mkdir(parents=True, exist_ok=True)
            cache.write_text(json.dumps({"stamp": stamp, "points": [[p.name, p.value] for p in points]}),
                             encoding="utf-8")
        except OSError:
            pass  # a cache that cannot be written is asked again next time
    return points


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
        languages (``navkit.i18n.register_package``) when it has any."""
        import navml
        from navkit import i18n

        navml.register(package)
        if locales:
            module = f"{package}.locales"
            if importlib.util.find_spec(module) is not None:
                i18n.register_package(module)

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

    def register_help(self, base: Any) -> str:
        """Help pages from *base* (a ``Path``, or ``importlib.resources.files(pkg) /
        "docs"``): a directory per language, as ``docs/`` has, English the
        fallback.  The prefix they are named under, :attr:`help_prefix`."""
        from navigator.lib.help import pages

        pages.register_root(self.help_prefix, base)
        self.on_close(lambda: pages.unregister_root(self.help_prefix))
        return self.help_prefix

    # -- what a plugin adds to the domains: drives, archives, F3, panels, ini data ----------

    def register_scheme(self, scheme: str, module: Any, *, sign: str = "", name: str = "", hint: str = "",
                        as_written: bool = False, caption: str = "", connect: Callable[..., Any] | None = None,
                        edit: Callable[..., Any] | None = None, shell: Callable[[Any], list[str]] | None = None,
                        manager: bool = False) -> None:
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
        lists it under Utilities > *Remote shell* too.  See
        :func:`navigator.lib.drives.sessions.register_scheme`."""
        from navigator.lib.drives import sessions

        sessions.register_scheme(scheme, getattr(module, "__name__", module), sign=sign, name=name, hint=hint,
                                 as_written=as_written, caption=caption, connect=connect, owner=self.name,
                                 edit=edit, shell=shell, manager=manager)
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

    def register_markup_format(self, name: str, masks: str, render: Callable[..., Any], *, label: str,
                               short: str = "") -> str:
        """Markup view renders names matching *masks*, when none of Navigator's
        formats takes them, with ``render(data, width, *, codec, unicode)`` (on a
        thread) into a ``navigator.lib.viewer.layout.Layout``; *label* names it in
        the mark.  The format's name, :meth:`own` of (*name*)."""
        from navigator.lib.viewer import registry

        full = self.own(name)
        registry.register_markup_format(full, masks, render, label=label, short=short, owner=self.name)
        self.on_close(lambda: registry.unregister_markup_format(full))
        return full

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
        ``quickrun.ini``, ``highlight.ini``, ``lsp.ini`` or ``macros.ini`` (the
        editor's, by name: the user's own of a name win) -- *source* the text or a
        ``Path`` -- read **after** the user's own, so the user's always win.  Call
        it in ``register``: a lexer or server already looked up is not looked up again."""
        from navigator.lib.config import associations

        associations.add_layer(file_name, source, self.name)
        self.on_close(lambda: associations.remove_layers(self.name))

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

    def register_panel_annotator(self, name: str, annotate: Callable[[Any, list[Any]], None]) -> str:
        """``annotate(location, entries)``, run on the thread that read a
        panel's directory -- every drive's, and a *Find:* listing's (then
        *location* is None and each entry's ``directory`` says where it is)
        -- before the panel shows it: put what the plugin knows of each entry
        in ``entry.extra`` (``entry.extra = entry.extra or {}``) under the
        plugin's own key, for its columns and orders.  It holds up the listing:
        keep it to what the file system answers quickly; for slow data keep a
        cache of your own and call :meth:`request_repaint`.  Its key, :meth:`own`
        of (*name*)."""
        from navigator.lib.appearance import panel_extras

        full = self.own(name)
        panel_extras.register_annotator(full, annotate, owner=self.name)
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
        the ``Panel::git`` part with that class.  The key, :meth:`own` of (*key*)."""
        from navigator.lib.appearance import panel_extras

        full = self.own(key)
        panel_extras.register_decoration(full, mark, when=when, owner=self.name)
        self.on_close(lambda: panel_extras.unregister_decoration(full))
        return full

    # -- popups and the Settings dialog (step 5) --------------------------------------------

    def contribute_context_menu(self, host: type, add: Callable[[Any, Any], None]) -> None:
        """Every right-click menu of a *host* (a widget class: ``Panel``,
        ``FileEditor``, ``FileViewer``...) gets what ``add(host, menu)`` adds with
        ``menu.add_item(caption, Command, before=/after=)`` -- after the host built
        its own, and taken out again when the box closes.  The command runs
        from the host, as the host's own items do."""
        from navml.widgets.menu.context_menu.context_menu import contribute, withdraw

        found = contribute(host, add, owner=self.name)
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
                      before: Any = None, after: Any = None) -> Any:
        """``menu.add_item(...)`` (a menu bar or a submenu, found as
        ``app.shell.menu.file``), the item taken out again when the plugin goes."""
        return self._added(menu, menu.add_item(text, command, key, before=before, after=after))

    def add_menu_submenu(self, menu: Any, text: str, *, before: Any = None, after: Any = None) -> Any:
        """``menu.add_submenu(...)``, taken out again when the plugin goes."""
        return self._added(menu, menu.add_submenu(text, before=before, after=after))

    def add_menu_line(self, menu: Any, *, before: Any = None, after: Any = None) -> Any:
        """``menu.add_line(...)``, taken out again when the plugin goes."""
        return self._added(menu, menu.add_line(before=before, after=after))

    def _added(self, menu: Any, entry: Any) -> Any:
        def remove() -> None:
            if entry.parent is menu:
                menu.remove_entry(entry)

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
class Plugin:
    """One plugin found, and how far it got."""

    name: str
    #: Where it came from: ``entry point NAME`` or its path.
    source: str
    #: ``found`` -> ``registered`` -> ``started`` -> ``stopped``; or ``failed``
    #: or ``disabled`` (named in ``[plugins] disabled``, never imported).
    state: str = "found"
    #: The module (or whatever the entry point named) once imported.
    module: Any = None
    #: Why it failed, one line.
    error: str = ""
    host: Host = field(init=False)

    def __post_init__(self) -> None:
        self.host = Host(self.name)


def _line(error: BaseException) -> str:
    return f"{type(error).__name__}: {error}".replace("\n", " ")


class Plugins:
    """The plugins of one run, in the order they are loaded: entry points by
    name, then the directory's by name."""

    def __init__(self, items: list[Plugin] | None = None) -> None:
        self.items: list[Plugin] = list(items or [])
        #: What went wrong, as lines for the terminal.
        self.problems: list[str] = []

    def __iter__(self) -> Iterator[Plugin]:
        return iter(self.items)

    def __len__(self) -> int:
        return len(self.items)

    def get(self, name: str) -> Plugin | None:
        return next((plugin for plugin in self.items if plugin.name == name), None)

    @property
    def names(self) -> list[str]:
        return [plugin.name for plugin in self.items]

    # -- finding -----------------------------------------------------------------------------

    @classmethod
    def discover(cls, *, folder: Path | None = None, disabled: tuple[str, ...] = (),
                 entry_points: list[Any] | None = None, cache: Path | None = None) -> Plugins:
        """The plugins there are: *entry_points* (the group's, when not given:
        :func:`installed`, kept in *cache* between starts),
        and *folder*'s (:func:`directory` unless given).  Nothing is imported
        yet.  A name found twice is loaded once, the entry point's."""
        found = cls()
        seen: set[str] = set()

        def add(name: str, source: str) -> Plugin | None:
            if name in seen:
                found.problems.append(f"plugin {name}: {source} is left out, the name is taken")
                return None
            seen.add(name)
            plugin = Plugin(name, source)
            if name in disabled:
                plugin.state = "disabled"
            found.items.append(plugin)
            return plugin

        points = installed(cache) if entry_points is None else entry_points
        for point in sorted(points, key=lambda each: each.name):
            plugin = add(point.name, f"entry point {point.name} = {point.value}")
            if plugin is not None:
                plugin.module = point
        place = directory() if folder is None else folder
        try:
            names = sorted(place.iterdir()) if place.is_dir() else []
        except OSError as error:
            found.problems.append(f"plugins: {place}: {error.strerror or error}")
            names = []
        for path in names:
            name = path.stem if path.is_file() else path.name
            if name.startswith((".", "_")) or not name.isidentifier():
                continue
            if path.is_file() and path.suffix != ".py":
                continue
            if path.is_dir() and not (path / "__init__.py").is_file():
                continue
            plugin = add(name, str(path))
            if plugin is not None and plugin.module is None:
                plugin.module = path
        return found

    # -- the three steps ---------------------------------------------------------------------

    def register(self, folder: Path | None = None) -> None:
        """Import each plugin and call its ``register(host)``.  *folder* is
        where the directory plugins were found; :func:`directory` unless given."""
        base = directory() if folder is None else folder
        for plugin in self.items:
            if plugin.state != "found":
                continue
            try:
                plugin.module = self._import(plugin, base)
                register = getattr(plugin.module, "register", None)
                if register is not None:
                    register(plugin.host)
                plugin.state = "registered"
            except Exception as error:
                self._fail(plugin, "loading", error)

    def _import(self, plugin: Plugin, base: Path) -> Any:
        wanted = plugin.module
        if isinstance(wanted, Path):
            parent = sys.modules.get(PACKAGE)
            if parent is None or list(getattr(parent, "__path__", ())) != [str(base)]:
                parent = types.ModuleType(PACKAGE)
                parent.__path__ = [str(base)]  # type: ignore[attr-defined]
                sys.modules[PACKAGE] = parent
                importlib.invalidate_caches()
            return importlib.import_module(f"{PACKAGE}.{plugin.name}")
        return wanted.load()

    async def start(self, app: Any) -> None:
        """Every registered plugin's ``start(app)``, in turn."""
        for plugin in self.items:
            if plugin.state != "registered":
                continue
            plugin.host.app = app
            try:
                await _call(getattr(plugin.module, "start", None), app)
                plugin.state = "started"
            except Exception as error:
                self._fail(plugin, "starting", error)

    async def stop(self, app: Any) -> None:
        """Every started plugin's ``stop(app)``, last started first, then
        what it subscribed is taken away.  Each is stopped whatever the one
        before did."""
        for plugin in reversed(self.items):
            if plugin.state not in ("started", "registered"):
                continue
            try:
                if plugin.state == "started":
                    await _call(getattr(plugin.module, "stop", None), app)
            except Exception as error:
                self._fail(plugin, "stopping", error)
            else:
                plugin.state = "stopped"
            self._close(plugin)

    def _close(self, plugin: Plugin) -> None:
        for error in plugin.host.close():
            self._log(error, f"plugin {plugin.name}: taking it away")

    def _fail(self, plugin: Plugin, what: str, error: BaseException) -> None:
        plugin.state = "failed"
        plugin.error = f"{what}: {_line(error)}"
        self._log(error, f"plugin {plugin.name}: {what}")
        self.problems.append(f"plugin {plugin.name}: {plugin.error}; it is left out (see errors.log)")
        self._close(plugin)

    @staticmethod
    def _log(error: BaseException, context: str) -> None:
        from navigator.lib.system import errorlog

        errorlog.append(error, context)


async def _call(function: Callable[[Any], Any] | None, app: Any) -> None:
    """*function*(*app*), awaited when it is ``async``, within :data:`START_TIMEOUT`."""
    if function is None:
        return
    result = function(app)
    if asyncio.iscoroutine(result) or isinstance(result, asyncio.Future):
        await asyncio.wait_for(result, START_TIMEOUT)
