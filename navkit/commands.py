"""Commands, and the key tables that bind keys to them.

A **command** is something the user can ask for -- *make a directory*, *close
this window*, *quit* -- named apart from any key that asks for it, so that a
key, a key bar button and a menu item can all ask for the same thing, and grey
out together when it cannot be done.  Turbo Vision's ``cmXXX`` constants are
the model; what is not taken from it is the global command *set*, because
whether a command can run here is a question the widget that would run it can
answer, and a set somebody has to keep in step cannot.

**A command is an event.**  ``class MakeDirectory(Command)`` is delivered to
``on_make_directory`` by the rule every event already follows, travels by
:meth:`navkit.widget.Widget.emit`, and is held to ``async def`` by the check
every handler already gets.  It starts where the keyboard is -- the focused
widget -- and walks up to the application, which is Turbo Vision's
``evCommand`` routing: the command goes to whoever holds the state it acts on,
wherever the key that asked for it was bound.

**A key may be a chord**, two or more keys pressed one after another and
written with a space between them: ``"ctrl+k b"``, WordStar's way of having
more commands than keys.  The application holds the keys that begin a chord
some table on the current path binds (:meth:`Application.chord`), and the key
that completes it is looked up as the whole chord.

**A key table is a class attribute**, ``keys = {"f7": MakeDirectory}``, merged
down the MRO the way ``emits`` is -- except that two tables naming one key are
two answers to one question, so the subclass's wins.  A value is a command
class, instantiated with no arguments, or an instance, which is how one command
carries a field: ``"alt+x": Quit(desktop=True)``.

**A command is enabled** if some widget on the way from the focus to the
application has its handler, and the nearest such widget does not veto it
through :meth:`~navkit.widget.Widget.enables`.  A disabled command's key is not
consumed: it carries on to the next table and to ``on_key``, the way a key
nobody bound would.  The check reads reactive state, so a key bar asking it
while it paints repaints when the answer changes.

``navkit/DESIGN.md``, *Commands and key tables*, records why each part went the
way it did.
"""

from __future__ import annotations

import asyncio
import sys
from collections.abc import Awaitable, Callable, Iterable, Mapping
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, ClassVar

from navkit.events import Event, _normalize

if TYPE_CHECKING:
    from navkit.application import Application
    from navkit.widget import Widget


@dataclass(frozen=True, slots=True)
class Command(Event):
    """Something the user can ask for, whatever asked.

    Subclass it once per command.  A command with no fields need not be a
    dataclass; one that carries a field -- which panel, which drive -- has to
    be, as every event with fields is.
    """

    #: What a key bar or a menu shows for this command.  Empty for a command
    #: nothing displays.
    title: ClassVar[str] = ""
    #: What a key bar shows in place of :attr:`title`, where that is too long
    #: for a row of ten F-keys (DN's status lines had their own short words:
    #: the editor's F5 was *Block*); empty for the title itself.
    key_title: ClassVar[str] = ""


#: What a key table maps a key to: a command class, or an instance of one.
Binding = type[Command] | Command


class KeyTableError(TypeError):
    """A key table that cannot mean anything, refused when its class is made."""


#: The modifiers a key spec may carry, in the order a canonical spec writes them.
MODIFIERS = ("ctrl", "alt", "shift", "super")


def _normal_spec(spec: str) -> str:
    """:func:`_normalize`, each key of a chord on its own."""
    return " ".join(_normalize(part) for part in spec.split())


def parse_key(spec: str) -> str:
    """*spec* in its canonical spelling, or :class:`ValueError` saying why not.

    A chord -- keys separated by blanks, ``"ctrl+k b"`` -- is each of its keys
    so checked and spelled.

    ``"Ctrl+Shift+F6"`` is ``"ctrl+shift+f6"``, which is what
    :attr:`KeyEvent.name` reports, so a table keyed by this is looked up
    directly.  Refused: an empty spec, a space inside one, and a modifier
    navkit does not know -- ``"cmd+s"`` would never match a key and would
    otherwise say so only by never working -- and a modifier with no key after
    it, ``"ctrl+"``, which would otherwise be read as a key called ``ctrl``.
    """
    if not isinstance(spec, str) or not spec.strip():
        raise ValueError(f"{spec!r} is not a key")
    if len(spec.split()) > 1:
        return " ".join(parse_key(part) for part in spec.split())
    if any(not part for part in spec.strip().split("+")):
        raise ValueError(f"{spec!r} is not a key: it has an empty part")
    normal = _normalize(spec)
    *mods, key = normal.split("+")
    unknown = [m for m in mods if m not in MODIFIERS]
    if unknown or key in MODIFIERS:
        raise ValueError(
            f"{spec!r} is not a key: modifiers are "
            f"{', '.join(MODIFIERS)}, joined to the key with '+'"
        )
    return normal


def layer_key(modifiers: Iterable[str], key: str) -> str:
    """*key* with *modifiers* held, in the canonical spelling.

    ``layer_key({"shift", "ctrl"}, "f6")`` is ``"ctrl+shift+f6"`` -- what a
    key table is keyed by, so a key bar showing the row for the modifiers held
    looks its keys up with this rather than spelling one by hand.
    """
    return parse_key("+".join([*modifiers, key]))


def command_of(binding: Binding) -> Command:
    """The command *binding* stands for, as an instance."""
    return binding() if isinstance(binding, type) else binding


def check_keys(cls: type) -> None:
    """Refuse a ``keys`` table that is not key specs mapped to commands.

    Called when the class is created, which is the earliest a typo can be
    reported and the only time it can be reported without the key being
    pressed: a table is read only when its key arrives.
    """
    table = vars(cls).get("keys")
    if table is not None:
        check_table(cls.__name__, table)


def check_table(owner: str, table: Any) -> dict[str, Binding]:
    """*table* under its keys' canonical spellings, or :class:`KeyTableError`.

    *owner* names the table in the message.  A spec is refused when it is not
    a key, when it names a key twice under two spellings -- ``"Ctrl+R"`` and
    ``"ctrl+r"`` -- because one of the two would be lost without a word, and
    when a key is bound both alone and as the start of a chord, which the
    chord would never let through.
    """
    if not isinstance(table, Mapping):
        raise KeyTableError(
            f"{owner}.keys must be a mapping of key to command, "
            f"not {type(table).__name__}"
        )
    seen: dict[str, str] = {}
    normal_table: dict[str, Binding] = {}
    for spec, binding in table.items():
        try:
            normal = parse_key(spec)
        except ValueError as error:
            raise KeyTableError(f"{owner}.keys: {error}") from None
        if normal in seen:
            raise KeyTableError(
                f"{owner}.keys binds {normal!r} twice, as "
                f"{seen[normal]!r} and {spec!r}"
            )
        seen[normal] = spec
        is_class = isinstance(binding, type) and issubclass(binding, Command)
        if not is_class and not isinstance(binding, Command):
            raise KeyTableError(
                f"{owner}.keys[{spec!r}] is {binding!r}, which is not "
                f"a Command class or instance"
            )
        normal_table[normal] = binding
    singles = {spec for spec in normal_table if " " not in spec}
    for normal in normal_table:
        if " " in normal and normal.split()[0] in singles:
            raise KeyTableError(
                f"{owner}.keys binds {normal.split()[0]!r} both alone and "
                f"as the start of the chord {normal!r}"
            )
    return normal_table


def table_keys(table: Mapping[str, Any]) -> set[str]:
    """*table*'s keys in their canonical spelling, chords whole."""
    return {_normal_spec(spec) for spec in table}


#: The tables put in place of a class's own at run time -- a user's rebinding
#: -- each with the base it is laid over: ``{cls: (base, table)}``.
_OVERRIDES: dict[type, tuple[type, dict[str, Binding]]] = {}

#: Overrides waiting for their class's module to be imported, by
#: ``"module:Class"``: ``make`` is called with the class the first time a
#: key table is looked up once the module is there.  A rebinding of a window
#: nobody has opened yet so costs nothing at the start.
_PENDING: dict[str, Callable[[type], None]] = {}


def override_keys_later(where: str, make: Callable[[type], None]) -> None:
    """Have *make* lay *where*'s override (``"package.module:Class"``) once
    that module has been imported -- :func:`override_keys` for a class not
    imported yet, which is left so.  Already imported, *make* runs now."""
    _PENDING[where] = make
    _settle()


def _settle() -> None:
    """Run the pending overrides whose module is imported now."""
    for where in [where for where in _PENDING if where.partition(":")[0] in sys.modules]:
        module, _, name = where.partition(":")
        cls = getattr(sys.modules[module], name, None)
        if cls is None:
            continue  # the module is still being executed
        _PENDING.pop(where)(cls)


def override_keys(cls: type, table: Mapping[str, Binding], base: type) -> None:
    """Make *cls*'s keys *base*'s keys and *table*, whatever its classes say.

    Everything the classes from *base* (exclusive) to *cls* bind is replaced,
    so a key can be taken away as well as given: both halves of a component,
    the markup's table and the hand-written one, are one table here.  A
    subclass of *cls* with no override of its own still adds its own keys
    over this, and *base*'s own override, if it has one, shows through.
    Checked as a class's table is, and read at the next key.
    """
    if base not in cls.__mro__ or base is cls:
        raise KeyTableError(f"{base.__name__} is not a base of {cls.__name__}")
    _OVERRIDES[cls] = (base, check_table(cls.__name__, table))


def restore_keys(cls: type | None = None) -> None:
    """Drop *cls*'s override, or every override, pending ones included,
    with no argument."""
    if cls is None:
        _OVERRIDES.clear()
        _PENDING.clear()
    else:
        if _PENDING:
            _settle()
        _OVERRIDES.pop(cls, None)


def default_keys(cls: type, base: type) -> dict[str, Binding]:
    """What *cls*'s own tables bind over *base*'s, overrides ignored: the
    classes from *base* (exclusive) to *cls*, a subclass winning."""
    merged: dict[str, Binding] = {}
    mro = cls.__mro__
    for klass in reversed(mro[: mro.index(base)]):
        for spec, binding in vars(klass).get("keys", {}).items():
            merged[_normal_spec(spec)] = binding
    return merged


def own_keys(cls: type, base: type) -> dict[str, Binding]:
    """What *cls* binds over *base* now: its override, else :func:`default_keys`."""
    if _PENDING:
        _settle()
    override = _OVERRIDES.get(cls)
    if override is not None and override[0] is base:
        return dict(override[1])
    return default_keys(cls, base)


#: Keys added to a class from outside -- a plugin's -- as ``{cls: {key:
#: (binding, owner)}}``.  They fill keys the class leaves free and **never take
#: one**: what the class binds, or the user rebinds (:func:`override_keys`), wins.
_ADDED: dict[type, dict[str, tuple[Binding, str]]] = {}


def add_keys(cls: type, table: Mapping[str, Binding], *, owner: str = "") -> list[str]:
    """Bind *table*'s keys on *cls* as well, for *owner*: the canonical keys added.

    For code that is not the class's -- a plugin giving a file panel a key.
    Refused with :class:`KeyTableError`, and nothing added, for a key *cls*
    binds already (its own, an ancestor's or a rebinding's: the first holder
    keeps it) or a table :func:`check_table` refuses; the user's keys always
    win, since an addition only fills what is free.  Taken back with
    :func:`remove_keys`.  Not listed in Options > Key bindings, which shows
    what a class declares.
    """
    added = check_table(f"{cls.__name__} (added)", table)
    current = key_table(cls)
    taken = [key for key in added if key in current]
    if taken:
        raise KeyTableError(
            f"{cls.__name__}: {', '.join(repr(key) for key in taken)} "
            f"{'is' if len(taken) == 1 else 'are'} bound already"
        )
    check_table(cls.__name__, {**current, **added})
    kept = _ADDED.setdefault(cls, {})
    for key, binding in added.items():
        kept[key] = (binding, owner)
    return list(added)


def remove_keys(owner: str, cls: type | None = None) -> int:
    """Every key *owner* added (:func:`add_keys`), to *cls* alone if given, gone; how many."""
    gone = 0
    for klass in [cls] if cls is not None else list(_ADDED):
        kept = _ADDED.get(klass)
        if not kept:
            continue
        for key in [key for key, (_, who) in kept.items() if who == owner]:
            del kept[key]
            gone += 1
        if not kept:
            del _ADDED[klass]
    return gone


def key_table(cls: type) -> dict[str, Binding]:
    """Every key *cls* binds, with a subclass's binding winning over its base's.

    Keyed by the canonical spelling, so a lookup by :attr:`KeyEvent.name`
    finds a key however the table spelled it.  A class with an override
    (:func:`override_keys`) is its base's keys and the override, in place of
    what the classes between them say.
    """
    if _PENDING:
        _settle()
    merged: dict[str, Binding] = {}
    for klass in reversed(cls.__mro__):
        override = _OVERRIDES.get(klass)
        if override is not None:
            base, table = override
            merged = key_table(base) | table
        else:
            for spec, binding in vars(klass).get("keys", {}).items():
                merged[_normal_spec(spec)] = binding
        for key, (binding, _owner) in _ADDED.get(klass, {}).items():
            merged.setdefault(key, binding)
    return merged


def chord_prefixes(table: Mapping[str, Binding]) -> set[str]:
    """Every key sequence that begins one of *table*'s chords without ending it."""
    found: set[str] = set()
    for spec in table:
        keys = spec.split()
        for length in range(1, len(keys)):
            found.add(" ".join(keys[:length]))
    return found


# -- where a command goes -------------------------------------------------------


def origin(app: Application, start: Widget | None = None) -> Widget | None:
    """The widget a command starts from: the one holding the keyboard.

    Asked the way :meth:`~navkit.widget.Widget.dispatch_key` asks it -- the
    focus path inside the modal, or inside the root -- so a command never
    starts somewhere a key could not have reached.  With nothing holding the
    keyboard it starts at the modal or the root itself.

    *start* overrides all of that with a widget of the caller's choosing.  A
    menu is the case it is for: while one is open it holds the input, so the
    question it asks -- *could Mkdir run?* -- is about the focus behind it.
    """
    if start is not None:
        return start
    scope = app.modal or app.root
    if scope is None:
        return None
    path = scope._focus_path()
    return path[0] if path else scope


def chain(app: Application, start: Widget | None = None) -> Iterable[Any]:
    """The origin, its ancestors, then the application: where a command goes."""
    widget = origin(app, start)
    while widget is not None:
        yield widget
        widget = widget.parent
    yield app


# -- commands from outside --------------------------------------------------------


@dataclass(frozen=True, eq=False)
class Extension:
    """A command somebody outside the widget tree runs -- a plugin's -- with
    the three answers a widget gives for one: whether it can run now
    (*enables*, and *refusal* for the reason), and whether it is a toggle that
    is on (*checks*).  Each is called with ``(app, command)``; *handler* is an
    ``async def`` that does the work and returns whether it did."""

    command: type[Command]
    handler: Callable[[Application, Command], Awaitable[Any]]
    enables: Callable[[Application, Command], bool] | None = None
    refusal: Callable[[Application, Command], str] | None = None
    checks: Callable[[Application, Command], bool | None] | None = None
    owner: str = ""


#: The commands run from outside, by class.
EXTENSIONS: dict[type, Extension] = {}


def extend(command: type[Command], handler: Callable[[Application, Command], Awaitable[Any]], *,
           enables: Callable[[Application, Command], bool] | None = None,
           refusal: Callable[[Application, Command], str] | None = None,
           checks: Callable[[Application, Command], bool | None] | None = None,
           owner: str = "") -> Extension:
    """Have *handler* run *command*, wherever it is asked for.

    For a command no widget handles: a menu item, a key (:func:`add_keys`) or
    the command palette asks for it like any other, and it is greyed out like
    any other.  **A widget on the way from the focus that has the command's own
    handler is asked first and decides** (see :func:`target`), so this cannot
    take over a command Navigator runs.  *handler* is held to ``async def``,
    as every handler is; one that raises is reported (``navkit.hooks``) and
    counts as run.  Undone by :func:`unextend`.
    """
    if not (isinstance(command, type) and issubclass(command, Command)):
        raise TypeError(f"{command!r} is not a Command class")
    if not asyncio.iscoroutinefunction(handler):
        raise TypeError(f"the handler of {command.__name__} must be `async def`; every handler is awaited")
    if command in EXTENSIONS:
        taken = EXTENSIONS[command].owner
        raise ValueError(f"{command.__name__} is run already" + (f" by {taken}" if taken else ""))
    found = EXTENSIONS[command] = Extension(command, handler, enables, refusal, checks, owner)
    return found


def unextend(command: type[Command], owner: str | None = None) -> bool:
    """*command* no longer run from outside (only if *owner* is the one that
    extended it, when given); whether it was."""
    found = EXTENSIONS.get(command)
    if found is None or (owner is not None and found.owner != owner):
        return False
    del EXTENSIONS[command]
    return True


def remove_extensions(owner: str) -> int:
    """Every command *owner* extended, taken back; how many."""
    mine = [found.command for found in EXTENSIONS.values() if found.owner == owner]
    for command in mine:
        del EXTENSIONS[command]
    return len(mine)


# -- commands a class is given from outside ----------------------------------------


@dataclass(frozen=True, eq=False)
class ClassExtension:
    """A command a widget class runs, given to it from outside -- a plugin's
    command for every editor.  As :class:`Extension`, but each of the three
    answers and *handler* are called with ``(widget, command)``: the widget on
    the way from the focus that runs it, so an answer is about *that* editor,
    and a menu greys and ticks per window as for a command of the class's own."""

    cls: type
    command: type[Command]
    handler: Callable[[Any, Any], Awaitable[Any]]
    enables: Callable[[Any, Any], bool] | None = None
    refusal: Callable[[Any, Any], str] | None = None
    checks: Callable[[Any, Any], bool | None] | None = None
    owner: str = ""


#: The commands given to classes from outside, by (class, command class).
CLASS_EXTENSIONS: dict[tuple[type, type], ClassExtension] = {}


def extend_class(cls: type, command: type[Command], handler: Callable[[Any, Any], Awaitable[Any]], *,
                 enables: Callable[[Any, Any], bool] | None = None,
                 refusal: Callable[[Any, Any], str] | None = None,
                 checks: Callable[[Any, Any], bool | None] | None = None,
                 owner: str = "") -> ClassExtension:
    """Have every *cls* (subclasses too) run *command* through *handler*.

    The handler is put on the class under the command's ``on_*`` name, so a
    key, a menu item and :meth:`~navkit.widget.Widget.emit` find it as they
    find one the class defines; :func:`target` asks the extension's
    *enables*/*refusal*/*checks*, not the class's own.  A class that already
    has a handler of that name -- its own or another extension's -- is
    refused.  *handler* is ``async def``; it returns whether it handled the
    command (None counts as yes), and what it raises is reported and counts as
    handled.  Undone by :func:`unextend_class`.
    """
    if not (isinstance(command, type) and issubclass(command, Command)):
        raise TypeError(f"{command!r} is not a Command class")
    if not asyncio.iscoroutinefunction(handler):
        raise TypeError(f"the handler of {command.__name__} must be `async def`; every handler is awaited")
    name = command.handler
    if getattr(cls, name, None) is not None:
        taken = getattr(getattr(cls, name), "__navkit_extension__", None)
        by = f" by {taken.owner}" if taken is not None and taken.owner else ""
        raise ValueError(f"{cls.__name__} runs {command.__name__} already{by}")
    found = ClassExtension(cls, command, handler, enables, refusal, checks, owner)

    async def run(widget: Any, event: Command) -> bool:
        try:
            return (await handler(widget, event)) is not False
        except Exception as error:
            from navkit.hooks import HOOKS

            HOOKS.report(error, f"{command.__name__} of {owner or 'unnamed'}")
            return True

    run.__name__ = name
    run.__qualname__ = f"{cls.__name__}.{name}"
    run.__navkit_extension__ = found  # type: ignore[attr-defined]
    setattr(cls, name, run)
    CLASS_EXTENSIONS[cls, command] = found
    return found


def unextend_class(cls: type, command: type[Command], owner: str | None = None) -> bool:
    """*command* no longer run by *cls* from outside (only if *owner* gave
    it, when given); whether it was."""
    found = CLASS_EXTENSIONS.get((cls, command))
    if found is None or (owner is not None and found.owner != owner):
        return False
    del CLASS_EXTENSIONS[cls, command]
    installed = cls.__dict__.get(command.handler)
    if getattr(installed, "__navkit_extension__", None) is found:
        delattr(cls, command.handler)
    return True


def remove_class_extensions(owner: str) -> int:
    """Every command *owner* gave a class, taken back; how many."""
    mine = [(found.cls, found.command) for found in CLASS_EXTENSIONS.values() if found.owner == owner]
    for cls, command in mine:
        unextend_class(cls, command)
    return len(mine)


def class_extension(widget: Any, command: Command) -> ClassExtension | None:
    """The :class:`ClassExtension` through which *widget* runs *command*, if it
    runs it that way."""
    return getattr(getattr(type(widget), command.handler, None), "__navkit_extension__", None)


class ClassRunner:
    """What :func:`target` answers with for a widget running a command through
    a :class:`ClassExtension`: the extension's answers, asked about the
    widget.  What they raise is reported and means *no*, as :class:`_Runner`'s."""

    def __init__(self, widget: Any, extension: ClassExtension) -> None:
        self.widget = widget
        self.extension = extension

    def _ask(self, function: Callable[..., Any] | None, command: Command, default: Any, failed: Any) -> Any:
        if function is None:
            return default
        try:
            return function(self.widget, command)
        except Exception as error:
            from navkit.hooks import HOOKS

            HOOKS.report(error, f"{self.extension.command.__name__} of {self.extension.owner or 'unnamed'}")
            return failed

    def refusal(self, command: Command) -> str:
        """The extension's reason not to run *command* here, translated; "" when it will."""
        return str(self._ask(self.extension.refusal, command, "", self.extension.owner or "?") or "")

    def enables(self, command: Command) -> bool:
        """Whether the widget runs *command* now: no refusal, and *enables* says so."""
        if self.refusal(command):
            return False
        return bool(self._ask(self.extension.enables, command, True, False))

    def checks(self, command: Command) -> bool | None:
        """Whether *command* is a toggle that is on here, off, or neither (None)."""
        return self._ask(self.extension.checks, command, None, None)


def _asked(candidate: Any, command: Command) -> Any:
    """Who answers for *candidate* about *command*: it, or the class
    extension it runs the command through."""
    extension = class_extension(candidate, command)
    return candidate if extension is None else ClassRunner(candidate, extension)


class _Runner:
    """What :func:`target` answers with for an :class:`Extension`: the same
    three questions a widget answers, and the work.  What the extension's
    functions raise is reported and means *no*, *nothing* or *done*, never a
    failure of the paint that asked."""

    def __init__(self, app: Application, extension: Extension) -> None:
        self.app = app
        self.extension = extension

    def _ask(self, function: Callable[..., Any] | None, command: Command, default: Any, failed: Any) -> Any:
        """*function*'s answer, *default* without one, *failed* when it raises."""
        if function is None:
            return default
        try:
            return function(self.app, command)
        except Exception as error:
            from navkit.hooks import HOOKS

            HOOKS.report(error, f"{self.extension.command.__name__} of {self.extension.owner or 'unnamed'}")
            return failed

    def refusal(self, command: Command) -> str:
        # Failing to say is a refusal: the owner's name is the tooltip's reason.
        return str(self._ask(self.extension.refusal, command, "", self.extension.owner or "?") or "")

    def enables(self, command: Command) -> bool:
        if self.refusal(command):
            return False
        return bool(self._ask(self.extension.enables, command, True, False))

    def checks(self, command: Command) -> bool | None:
        return self._ask(self.extension.checks, command, None, None)

    async def run(self, command: Command) -> bool:
        try:
            await self.extension.handler(self.app, command)
        except Exception as error:
            from navkit.hooks import HOOKS

            HOOKS.report(error, f"{self.extension.command.__name__} of {self.extension.owner or 'unnamed'}")
        return True


def target(app: Application, command: Command, start: Widget | None = None) -> Any:
    """Whoever would run *command* now, or None if it is disabled.

    The nearest object on :func:`chain` with a handler decides: it runs the
    command unless its ``enables`` says no, and a no from it is final.  Asking
    further out would let a distant handler answer for a command the nearer
    one has just declared impossible here.  A command no one on the chain
    handles falls to :func:`extend`'s, when it has one.
    """
    for candidate in chain(app, start):
        if getattr(candidate, command.handler, None) is not None:
            asked = _asked(candidate, command)
            return asked if asked.enables(command) else None
    extension = EXTENSIONS.get(type(command))
    if extension is not None:
        runner = _Runner(app, extension)
        return runner if runner.enables(command) else None
    return None


def enabled(
    app: Application, binding: Binding, start: Widget | None = None
) -> bool:
    """Whether *binding*'s command would run if it were asked for now."""
    return target(app, command_of(binding), start) is not None


def disabled_reason(
    app: Application, binding: Binding, start: Widget | None = None
) -> str:
    """Why *binding*'s command would not run if asked for now: the
    ``refusal`` of the object :func:`target` asks, translated, or ``""`` --
    when it would run, when nobody has its handler, or when the one that
    vetoes it only overrides ``enables`` and gives no reason."""
    command = command_of(binding)
    for candidate in chain(app, start):
        if getattr(candidate, command.handler, None) is not None:
            candidate = _asked(candidate, command)
            if candidate.enables(command):
                return ""
            refusal = getattr(candidate, "refusal", None)
            return refusal(command) if refusal is not None else ""
    extension = EXTENSIONS.get(type(command))
    if extension is not None:
        return _Runner(app, extension).refusal(command)
    return ""


def checked(
    app: Application, binding: Binding, start: Widget | None = None
) -> bool | None:
    """Whether *binding*'s command is a toggle that is on now, off now, or
    neither (None) -- asked of the object that would run it, through its
    ``checks``.  A disabled command is neither."""
    command = command_of(binding)
    runner = target(app, command, start)
    return None if runner is None else runner.checks(command)


async def run(
    app: Application, binding: Binding, start: Widget | None = None
) -> bool:
    """Ask for *binding*'s command.  False if disabled or nobody claimed it.

    Emitted from :func:`origin`, so it walks the same chain :func:`target`
    looked along; a handler returning False passes it outward as with any
    event.
    """
    command = command_of(binding)
    runner = target(app, command, start)
    if runner is None:
        return False
    if isinstance(runner, _Runner):
        return await runner.run(command)
    first = origin(app, start)
    if first is not None:
        return await first.emit(command)
    # No tree at all: the application is the whole chain.
    from navkit.widget import _call

    return await _call(app, command, getattr(app, command.handler))


def bindings(app: Application, start: Widget | None = None) -> dict[str, Command]:
    """Every key that asks for a command right now, and the command it asks for.

    What a key bar shows.  The tables along :func:`chain` from the outside in,
    so the nearest binding of a key wins -- and the application's own table
    last of all, since it is consulted before any widget's and so wins every
    tie.  **Ordered nearest first**, each table in its own declaration order
    and the application's after them all, which is the order a key bar shows
    a row of letters in -- the focused window's own before the desktop's.
    While a modal is up the application's table is not consulted, and
    is not shown -- unless *start* names the widget to ask from and it lies
    outside the modal, which is a caller asking about the focus behind the
    modal.  A *start* inside it (a dialog's button asking for its Enter) is
    asking about the modal, where the application's table stands aside.
    """
    tables = [key_table(type(widget)) for widget in chain(app, start)][:-1]
    found: dict[str, Command] = {}
    for table in tables:
        for key, binding in table.items():
            if key not in found:
                found[key] = command_of(binding)
    modal = app.modal
    if modal is None or (start is not None and not modal._holds(start)):
        found.update(
            {key: command_of(b) for key, b in key_table(type(app)).items()}
        )
    return found


#: How :func:`key_label` spells the keys whose names are not their caption.
_KEY_LABELS = {
    "pageup": "PgUp",
    "pagedown": "PgDn",
    "delete": "Del",
    "insert": "Ins",
    "backspace": "BkSp",
    "escape": "Esc",
    "enter": "Enter",
    "tab": "Tab",
    "space": "Space",
    "plus": "+",
    "kp_plus": 'Gray "+"',
    "kp_minus": 'Gray "-"',
    "kp_multiply": 'Gray "*"',
    "kp_divide": 'Gray "/"',
    "home": "Home",
    "end": "End",
    "up": "Up",
    "down": "Down",
    "left": "Left",
    "right": "Right",
}


def key_label(spec: str) -> str:
    """A key as a menu or a status line shows it: ``"ctrl+f5"`` is ``Ctrl-F5``.

    Turbo Vision's spelling, which DOS Navigator's menus use throughout --
    modifiers capitalised and joined with a hyphen, function keys and letters
    upper case.
    """
    normal = parse_key(spec)
    if " " in normal:
        # A chord, as DN's menus wrote one: ``Ctrl-K C``.
        return " ".join(key_label(part) for part in normal.split())
    *mods, key = normal.split("+")
    name = _KEY_LABELS.get(key, key.upper() if len(key) <= 3 else key.title())
    return "-".join([*(m.title() for m in mods), name])


def key_for(
    app: Application, binding: Binding, start: Widget | None = None
) -> str | None:
    """The key that asks for *binding*'s command right now, or None.

    What a menu item shows beside its caption: read off the same tables a key
    press is, so the caption cannot claim a key that does something else.
    """
    command = command_of(binding)
    for key, bound in bindings(app, start).items():
        if bound == command:
            return key
    return None
