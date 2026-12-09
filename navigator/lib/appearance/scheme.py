"""Where a colour scheme comes from.

Colour is split from structure and neither half is authored by hand:
``navigator.nss`` holds the rules and defines no variable, so it does not parse
alone, and a theme defines every variable and no rule.  One is always loaded
after the other, which is what this module is for.

Kept apart from the widgets that read it, and not only for tidiness: the
desktop resolves against a sheet and a sheet is checked against the properties
widgets declare, so a module holding both would have to be careful about the
order of its own contents.  Here the question does not arise.
"""

from __future__ import annotations

import re

from functools import cache
from importlib.resources import files
from pathlib import Path
from typing import Any

from navkit.stylesheet import Stylesheet, StylesheetError, load, load_cached


#: Where sheets live.  A directory rather than a single file because a theme is
#: nothing more than another ``.nss`` loaded after the default one, so this is
#: also where one would be dropped.
#:
#: Located through the package rather than by walking out from ``__file__``,
#: so it resolves the same from a source checkout, from an installed copy, and
#: whether this module is run as ``__main__`` or imported by name.
STYLES = Path(str(files("navigator.styles")))

#: What the screens are made of: the rules, in terms of variables it does not
#: define.  It does not parse on its own; a palette always follows it.
SCHEME_PATH = STYLES / "navigator.nss"
#: Every entry's text attributes, between the rules and the theme
#: (``attributes.nss``): what Options > Colors sets beyond the colours.
ATTRIBUTES_PATH = STYLES / "attributes.nss"

#: The palettes, one per colour scheme, each defining every variable the sheet
#: above reads.  They are DOS Navigator's own ``COLORS/*.PAL`` files decoded by
#: ``tools/palconv.py``, so retheming is picking one rather than writing one.
THEMES = STYLES / "themes"

#: What a palette given as text is called in an error.
PALETTE_SOURCE = "<palette>"

#: The scheme DOS Navigator itself starts in -- ``DEFAULT.PAL``.
DEFAULT_THEME = "default"


def _theme_dirs() -> list[Path]:
    """Where a theme is looked for by name: the user's own first (Store
    palette's default directory, ``~/.config/navigator/themes``), so one
    stored under a shipped name is the one that loads, then the shipped ones."""
    from navigator.lib.appearance.palette import user_themes

    return [user_themes(), THEMES]


def theme_names() -> list[str]:
    """Every theme that can be asked for by name, the user's among them."""
    found: set[str] = set()
    for directory in _theme_dirs():
        try:
            found.update(path.stem for path in directory.glob("*.nss"))
        except OSError:
            pass
    return sorted(found)


def theme_path(theme: str) -> Path:
    """The file *theme* names; ``LookupError`` for none."""
    for directory in _theme_dirs():
        path = directory / f"{theme}.nss"
        if path.is_file():
            return path
    raise LookupError(f"no theme {theme!r}; there is " + ", ".join(theme_names()))


#: Sheets plugins add, by name: a ``Path`` is read when the scheme is, any
#: text is the sheet itself.  Loaded after the theme and before *extra*'s
#: (the user's palette), so a rule of theirs is a theme's to restyle and a
#: palette's variable still wins.
PLUGIN_SHEETS: dict[str, str | Path] = {}

#: What was wrong with a plugin's sheet, one line each; the sheet is gone.
SHEET_PROBLEMS: list[str] = []


def register_sheet(name: str, source: str | Path) -> None:
    """Add a plugin's ``.nss`` -- *source* a ``Path`` to read, or the text --
    to every scheme loaded from now on.  *name* is what an error calls it.
    **Before the scheme is loaded** (``register``, not ``start``): a scheme
    already made is not made again.  A sheet that cannot be read or parsed
    is left out, said in :data:`SHEET_PROBLEMS` and ``errors.log``, and the
    rest load.  ``ValueError`` for a name in use."""
    if name in PLUGIN_SHEETS:
        raise ValueError(f"there is a stylesheet called {name!r} already")
    PLUGIN_SHEETS[name] = source


def unregister_sheet(name: str) -> None:
    """Take back the sheet :func:`register_sheet` added as *name*: schemes loaded from now on go without it."""
    PLUGIN_SHEETS.pop(name, None)


def plugin_sources() -> list[tuple[str, str]]:
    """The plugins' sheets as ``(name, text)``; one that cannot be read is dropped."""
    found: list[tuple[str, str]] = []
    for name, source in list(PLUGIN_SHEETS.items()):
        if isinstance(source, Path):
            try:
                found.append((name, renamed(source.read_text(encoding="utf-8"))))
            except OSError as error:
                _drop_sheet(name, error)
        else:
            found.append((name, renamed(source)))
    return found


def _drop_sheet(name: str, error: BaseException) -> None:
    from navigator.lib.system import errorlog

    PLUGIN_SHEETS.pop(name, None)
    SHEET_PROBLEMS.append(f"stylesheet {name}: {error}; it is left out (see errors.log)")
    errorlog.append(error, f"stylesheet {name}")


def load_scheme(theme: str = DEFAULT_THEME, *extra) -> Stylesheet:
    """The rules, with *theme*'s palette merged over them.

    Merged rather than concatenated: the palette is only variable definitions,
    and those resolve across sheets before any rule is read, so a palette needs
    no rules of its own and cannot accidentally out-specify one.

    *extra* is anything :func:`~navkit.stylesheet.read` accepts, loaded last --
    a path to a sheet of one's own, or a ``(name, text)`` pair.

    **The widgets are imported first, and that import is the whole reason this
    function has a body rather than being a constant.**  A sheet is checked
    against the properties widgets declare, and a widget declares them by its
    class body running -- so ``navigator.nss``'s ``icons: auto`` is an unknown
    property until :class:`~navigator.widgets.manager.panel.Panel` has been imported.
    While every screen lived in one module that was a rule about where to put
    the parse; now it is a rule about what to import before it, so the import
    is here instead of being left to whoever calls.  Ordering is the price of
    catching a misspelled property at its ``.nss`` line.
    """
    _import_widgets()
    while True:
        plugins = plugin_sources()
        try:
            # The sheets are read either way: they are the cache's key.
            sources = [_source(item) for item in (SCHEME_PATH, ATTRIBUTES_PATH, theme_path(theme), *plugins, *extra)]
            if CACHE_DIR is None:
                return load(sources)
            return load_cached(sources, CACHE_DIR)
        except StylesheetError as error:
            # A plugin's sheet that will not parse costs that sheet, not the scheme.
            if error.filename in PLUGIN_SHEETS:
                _drop_sheet(error.filename, error)
                continue
            # One that breaks another sheet -- redefining a variable a rule
            # of Navigator's reads -- is found by taking them one at a time.
            if not plugins or not _drop_breaking(theme, plugins, extra):
                raise


def _drop_breaking(theme: str, plugins: list[tuple[str, str]], extra: tuple[Any, ...]) -> bool:
    """The plugins' sheets added one at a time to the theme's; each one the
    scheme will not parse with is dropped.  Whether any was."""
    base = [_source(item) for item in (SCHEME_PATH, ATTRIBUTES_PATH, theme_path(theme))]
    tail = [_source(item) for item in extra]
    try:
        load([*base, *tail])
    except StylesheetError:
        return False  # broken without any plugin's: none of them is to blame
    kept: list[tuple[str, str]] = []
    dropped = False
    for sheet in plugins:
        try:
            load([*base, *kept, sheet, *tail])
        except StylesheetError as error:
            _drop_sheet(sheet[0], error)
            dropped = True
            continue
        kept.append(sheet)
    return dropped


#: Where :func:`load_scheme` keeps the sheet it parsed for the next start
#: (``navkit.stylesheet.load_cached``), or None to parse every time.  Set by
#: ``main()`` alone, so a test or a tool never reads a cache.
CACHE_DIR: Path | None = None


#: Names a sheet written before 2026-12-09 may use, and what they are now: the status colours and the panel's
#: decoration part were git's while git was Navigator's own, and are every version control's (the git, vcs and
#: tags plugins').  A user's palette or theme, or a plugin installed before, still reads.
_RENAMED = re.compile(r"\$git-(modified|added|deleted|renamed|untracked|ignored|conflict)\b|Panel::git\b")


def renamed(text: str) -> str:
    """*text*, a sheet, with the names :data:`_RENAMED` lists in their present spelling."""
    if "git" not in text:
        return text
    return _RENAMED.sub(lambda found: f"$vcs-{found.group(1)}" if found.group(1) else "Panel::mark", text)


def _source(item: str | Path | tuple[str, str]) -> tuple[str, str]:
    """An *extra* sheet as a ``(name, text)`` pair (old names in their new spelling, :func:`renamed`);
    ``StylesheetError`` for a file that cannot be read, as :func:`~navkit.stylesheet.read` raises."""
    if isinstance(item, tuple):
        return item[0], renamed(item[1])
    try:
        return (str(item), renamed(Path(item).read_text(encoding="utf-8")))
    except OSError as exc:
        raise StylesheetError(f"cannot read {item}: {exc.strerror or exc}", 0, str(item)) from exc


def _import_widgets() -> None:
    import navml.widgets

    import navigator.widgets.manager.panel  # noqa: F401 -- declares `icons'

    # And every library widget, because the sheet below styles them and a
    # `StyleProperty' is registered by its class body running.  One call
    # rather than a list of imports: a list is a thing to forget.
    navml.widgets.import_all()


def theme_sources(theme: str = DEFAULT_THEME) -> list[tuple[str, str]]:
    """The rules, the attributes and *theme*, read: what :func:`scheme_from`
    parses.  The disk half of :func:`load_scheme`, for a caller that parses
    the same three again and again -- Options > Colors, at every change --
    and reads them once, on a thread.  Raises ``OSError`` and ``LookupError``."""
    return [*((str(path), renamed(path.read_text(encoding="utf-8")))
              for path in (SCHEME_PATH, ATTRIBUTES_PATH, theme_path(theme))), *plugin_sources()]


def scheme_from(sources: list[tuple[str, str]], *extra: tuple[str, str]) -> Stylesheet:
    """:func:`theme_sources`' sheets parsed, with *extra* loaded last (old names in their new spelling)."""
    _import_widgets()
    return load([*sources, *(_source(each) for each in extra)])


def palette_source(text: str) -> tuple[str, str]:
    """A palette's *text*, as :func:`scheme_from` takes it."""
    return (PALETTE_SOURCE, text)


def user_scheme(theme: str = DEFAULT_THEME, unmarked: str = DEFAULT_THEME) -> tuple[Stylesheet, str | None]:
    """*theme* with the user's palette for it (Options > Colors,
    ``palettes/<theme>.nss``) over it, and what was wrong with the palette,
    or None.  A palette that cannot be read or parsed is left out, so a broken
    hand edit costs its colours and not the session.

    Each theme has its own: a palette is what differs from the theme it was
    made over, and laid over another it recoloured that one in the first
    one's colours.  Without one, the single ``palette.nss`` Navigator kept
    before is used if it was made over *theme* -- by what its header says, or
    for one too old to say, if *theme* is *unmarked*, the configured one."""
    from navigator.lib.appearance.palette import legacy_palette_path, palette_path, palette_theme

    path = palette_path(theme)
    if not path.is_file():
        path = legacy_palette_path()
        try:
            made_over = palette_theme(path.read_text(encoding="utf-8")) or unmarked
        except FileNotFoundError:
            return load_scheme(theme), None
        except OSError as error:
            return load_scheme(theme), str(error)
        if made_over != theme:
            return load_scheme(theme), None
    try:
        return load_scheme(theme, path), None
    except StylesheetError as error:
        return load_scheme(theme), str(error)


@cache
def default_scheme() -> Stylesheet:
    """The scheme a desktop that does not ask for a theme resolves against.

    Parsed once, because a sheet is immutable and every such desktop wants the
    same one -- but parsed on the first *call* rather than at import, which is
    what lets :func:`load_scheme` import the widgets it needs without this
    module importing them at its own import time.
    """
    return load_scheme()
