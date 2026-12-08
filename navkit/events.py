"""Terminal events.

Everything the outside world does to the application arrives as one of these:
keys, mouse actions, terminal resizes and bracketed pastes.  A widget's own
events -- "this button was pressed" -- are the same objects travelling the
other way, through :meth:`navkit.widget.Widget.emit`.  Events are
immutable value objects: handlers report that they consumed an event by
returning ``True``, never by mutating it.

Every event class knows the name of the handler that receives it.  It is
derived from the class name rather than registered anywhere -- strip a
trailing ``Event``, snake-case the rest, prefix ``on_`` -- so ``KeyEvent``
reaches ``on_key`` and a ``ClickEvent`` declared elsewhere reaches
``on_click`` without asking anybody.  The rule is old enough here that the
classes are named to fit it rather than the other way round -- which is why
:class:`MouseClickEvent` is called that and not ``MouseEvent``, and why
nothing below sets ``handler`` by hand.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field, replace
from typing import ClassVar

#: Splits a CamelCase name before each capital that is not the first.
_CAMEL = re.compile(r"(?<!^)(?=[A-Z])")


def handler_name(class_name: str) -> str:
    """The handler ``class_name`` is delivered to: ``KeyEvent`` -> ``on_key``."""
    stem = class_name[:-5] if class_name.endswith("Event") and len(class_name) > 5 else class_name
    return "on_" + _CAMEL.sub("_", stem).lower()


def emitted(cls: type) -> frozenset[type[Event]]:
    """Every event *cls* and its bases declare they emit.

    The counterpart of :func:`navkit.reactive.declarations` for events, and
    the one place a widget's emitted surface is answered for -- a reader, a
    type checker and navml's code generator all ask this rather than looking
    for ``emit`` calls.

    **It unions over the MRO rather than shadowing**, which is where it parts
    company with ``declarations()``: an override there replaces what it
    inherits, because two declarations of one name are two versions of the
    same attribute.  A subclass that emits something new is *adding* to what
    its base emits, never replacing it, so a derived component need not name
    its base's events to keep them.
    """
    found: set[type[Event]] = set()
    for klass in cls.__mro__:
        found.update(vars(klass).get("emits", ()))
    return frozenset(found)


@dataclass(frozen=True, slots=True)
class Event:
    """Base class for everything the event loop dispatches.

    :attr:`handler` is the attribute name a dispatcher looks for -- on a
    widget, on one of its ancestors, or on the application.  A subclass gets
    its own rather than inheriting one, so ``DoubleClickEvent`` reaches
    ``on_double_click`` and not the ``on_click`` it refines; declare
    ``handler: ClassVar[str] = "on_whatever"`` in the class body to override.
    """

    #: Where this event is delivered.  Derived in ``__init_subclass__``.
    handler: ClassVar[str] = "on_event"

    def __init_subclass__(cls, **kwargs: object) -> None:
        # Not the zero-argument ``super()``: ``@dataclass(slots=True)``
        # *replaces* the class it decorates, and the ``__class__`` cell the
        # implicit form closes over still names the pre-slots ``Event``, which
        # no subclass of the new one is an instance of.  Naming the global
        # resolves it at call time, after the rebuild.
        super(Event, cls).__init_subclass__(**kwargs)  # noqa: UP008
        if "handler" not in cls.__dict__:
            cls.handler = handler_name(cls.__name__)


#: Keys whose ``key`` a spec cannot spell, and the name they go by instead.
#: A spec may hold no blank, and ``+`` is what joins a modifier to its key,
#: so ``"ctrl++"`` would parse as nothing.  The ``key`` itself is unchanged
#: -- it is what types -- and only :attr:`KeyEvent.name` reads this.
_KEY_NAMES = {" ": "space", "+": "plus"}


def _normalize(spec: str) -> str:
    """Canonicalise a key spec such as ``"Ctrl+F10"`` into ``"ctrl+f10"``."""
    parts = [p.strip().lower() for p in spec.split("+") if p.strip()]
    if not parts:
        return ""
    *mods, key = parts
    order = {"ctrl": 0, "alt": 1, "shift": 2, "super": 3}
    mods = sorted(set(mods), key=lambda m: order.get(m, 99))
    return "+".join([*mods, key])


@dataclass(frozen=True, slots=True)
class KeyEvent(Event):
    """A single key press.

    ``key`` is the canonical name of the key: a single character for printable
    keys (always lower case -- capitals are reported as ``shift`` plus the
    letter's ``char``), or a name such as ``"f10"``, ``"pagedown"``, ``"enter"``
    or ``"escape"``.  ``char`` carries the text the key produces, if any.
    """

    key: str
    char: str | None = None
    ctrl: bool = False
    alt: bool = False
    shift: bool = False
    #: The Super (Windows, Command) key, which only the kitty keyboard
    #: protocol reports; ``super_`` because ``super`` is the builtin.
    super_: bool = False
    #: Whether a :class:`KeyReleaseEvent` will follow this press.  True only
    #: for a key the terminal sent in the kitty keyboard protocol's form, the
    #: one route that reports a release; a widget that acts on the release
    #: reads this to know whether it may wait for one.  Not compared, because
    #: it says how the key travelled rather than which key it was.
    releases: bool = field(default=False, compare=False)
    #: The Latin key in the same place on a US keyboard, when the layout in
    #: use (Hebrew, Arabic) typed something else under a modifier: Alt+ס is
    #: ``key="ס"``, ``base="x"``.  kitty's protocol reports it; for a legacy
    #: terminal's Alt it comes from :mod:`navkit.keyboard`.  Not compared,
    #: like ``releases``: it is another name for the same key.  The
    #: application offers the key as typed first, everywhere, and only a key
    #: nobody took is offered again as :meth:`as_base` -- so a Hebrew menu's
    #: Alt+ק opens its menu, and Alt+ס, which nothing claims, still quits.
    base: str | None = field(default=None, compare=False)

    def as_base(self) -> KeyEvent:
        """This key as the Latin key in its place (:attr:`base`) was pressed."""
        if self.base is None:
            return self
        char = None if self.ctrl or self.char is None else self.base
        return replace(self, key=self.base, char=char, base=None)

    @property
    def name(self) -> str:
        """The full key name including modifiers, e.g. ``"ctrl+alt+f5"``."""
        mods = []
        if self.ctrl:
            mods.append("ctrl")
        if self.alt:
            mods.append("alt")
        if self.shift:
            mods.append("shift")
        if self.super_:
            mods.append("super")
        return "+".join([*mods, _KEY_NAMES.get(self.key, self.key)])

    def matches(self, *specs: str) -> bool:
        """True if this key press is any of *specs* (``"ctrl+q"``, ``"f10"``)."""
        return any(self.name == _normalize(spec) for spec in specs)

    @property
    def is_printable(self) -> bool:
        """True if this key produced text that a text widget should insert."""
        return (
            bool(self.char) and not self.ctrl and not self.alt and not self.super_
            and self.char >= " "
        )


@dataclass(frozen=True, slots=True)
class KeyReleaseEvent(Event):
    """A key let go, named exactly as its :class:`KeyEvent` was.

    A class of its own rather than a flag on :class:`KeyEvent`, so no key
    table, ``on_key`` or child program ever sees a release it was not written
    for.  Only a terminal speaking the kitty keyboard protocol sends one --
    :attr:`KeyEvent.releases` says whether to expect it -- and it is offered
    to the focused widget alone, because a release means something only to
    whoever took the press.
    """

    key: str
    char: str | None = None
    ctrl: bool = False
    alt: bool = False
    shift: bool = False
    super_: bool = False

    @property
    def name(self) -> str:
        """The full key name including modifiers, as :attr:`KeyEvent.name`."""
        held = (("ctrl", self.ctrl), ("alt", self.alt), ("shift", self.shift), ("super", self.super_))
        mods = [m for m, on in held if on]
        return "+".join([*mods, _KEY_NAMES.get(self.key, self.key)])

    def matches(self, *specs: str) -> bool:
        """True if this release is of any of *specs*, as :meth:`KeyEvent.matches`."""
        return any(self.name == _normalize(spec) for spec in specs)


@dataclass(frozen=True, slots=True)
class MouseClickEvent(Event):
    """A mouse action at zero-based cell coordinates *x*, *y*.

    ``button`` is one of ``left``, ``middle``, ``right``, ``wheel_up``,
    ``wheel_down``, ``wheel_left``, ``wheel_right`` or ``none``; ``action`` is
    ``press``, ``release`` or ``move``.

    **The name is narrower than the class, and deliberately so.**  This is
    every mouse action the terminal reports, a drag and a wheel notch
    included -- not only a click.  It is named for the handler rather than the
    other way round: ``on_mouse_click`` is what the derivation rule produces
    from this class name, and pinning the handler with an explicit
    ``handler`` instead would have put the first hole in a table whose value
    is that a reader can predict one from the other.  So **check ``action``
    and ``button``**; a handler that assumes a click will also run on every
    move of a held button.  ``navkit/DESIGN.md``, *The handler name is read
    off the event class*, records the trade.
    """

    x: int
    y: int
    button: str = "none"
    action: str = "press"
    ctrl: bool = False
    alt: bool = False
    shift: bool = False

    @property
    def is_wheel(self) -> bool:
        """Whether this is a wheel turn rather than a button press."""
        return self.button.startswith("wheel_")

    def translated(self, dx: int, dy: int) -> MouseClickEvent:
        """The same action, moved into another widget's coordinates."""
        return replace(self, x=self.x + dx, y=self.y + dy)


@dataclass(frozen=True, slots=True)
class DoubleClickEvent(MouseClickEvent):
    """One button pressed twice at one cell, inside the double-click window.

    A statement about *input*, not about meaning.  navkit says the two presses
    happened close together in one place and never that the thing under them
    should open -- that is the application's, exactly as navkit says F10 was
    pressed and never that F10 quits.  The terminal reports no such thing
    itself: SGR gives ``press``, ``release`` and ``move``, so this is
    synthesised from two presses and a clock, the way a lone ``ESC`` becomes
    an escape key.  See *Double-click: a timer, not a meaning* in
    ``navkit/DESIGN.md``.

    It carries the press it completed -- same cell, same button, same
    modifiers, ``action`` still ``"press"`` -- so a handler filters by button
    the way one reading a plain press already does.

    Delivered to ``on_double_click`` and never to ``on_mouse_click``: the handler
    name is derived from the class and both dispatch walks read it.  A widget
    defining no ``on_double_click`` is skipped, and skipped is what "did not
    claim it" already means there, so the event falls outward to an ancestor
    exactly as an unhandled press does and nothing needs a stub.

    **A `MouseClickEvent`, so that routing costs nothing.**  :meth:`translated`
    rebuilds through :func:`~dataclasses.replace`, which keeps the subclass,
    so the inward coordinate shift, the hit test and the modal reroute all
    work on one of these without knowing it exists.  The price is that
    ``isinstance(event, MouseClickEvent)`` is true of it -- relied on in
    ``Application._handle``, and a trap anywhere that meant *only* a plain
    mouse action.
    """

    @classmethod
    def of(cls, press: MouseClickEvent) -> DoubleClickEvent:
        """The same press, re-raised as the double-click it completed."""
        return cls(
            x=press.x,
            y=press.y,
            button=press.button,
            action=press.action,
            ctrl=press.ctrl,
            alt=press.alt,
            shift=press.shift,
        )


@dataclass(frozen=True, slots=True)
class ClickOutsideEvent(MouseClickEvent):
    """A press that landed outside the modal holding the input.

    Such a press reaches nothing in the tree -- the widgets under it are out
    of reach -- so navkit offers it to the modal itself, in the modal's own
    coordinates (which put it beyond its edges), under ``on_click_outside``.
    Delivered for a button press only, never a wheel, a move, a release or a
    double-click.  What it *means* is the modal's: navkit dismisses nothing,
    and a modal with no ``on_click_outside`` ignores it as it always did.
    """

    @classmethod
    def of(cls, press: MouseClickEvent) -> ClickOutsideEvent:
        """The same press, re-raised as one that missed the modal."""
        return cls(
            x=press.x,
            y=press.y,
            button=press.button,
            action=press.action,
            ctrl=press.ctrl,
            alt=press.alt,
            shift=press.shift,
        )


@dataclass(frozen=True, slots=True)
class ContextMenuEvent(MouseClickEvent):
    """A right press, offered a second time as a request for a context menu.

    Like :class:`DoubleClickEvent`, a statement about *input* raised after the
    press it came from: the press is delivered first, as it always was, so a
    widget that gives the right button a meaning of its own (DOS Navigator's
    panels selected with it) still has it; then this follows the same route
    under ``on_context_menu``.  A widget that took the press for itself
    declines this one by not claiming it.  What a menu *is* belongs to the
    widget library -- navkit only says where the user asked for one.

    Not raised while a widget holds the mouse capture, nor for a press outside
    the modal.
    """

    @classmethod
    def of(cls, press: MouseClickEvent) -> ContextMenuEvent:
        """The same press, re-raised as a request for the menu under it."""
        return cls(
            x=press.x,
            y=press.y,
            button=press.button,
            action=press.action,
            ctrl=press.ctrl,
            alt=press.alt,
            shift=press.shift,
        )


@dataclass(frozen=True, slots=True)
class ResizeEvent(Event):
    """The terminal window changed size."""

    width: int
    height: int


@dataclass(frozen=True, slots=True)
class PasteEvent(Event):
    """Text pasted while bracketed paste mode was active.

    *origin* is where it came from: ``"terminal"``, a paste the terminal made
    on its own; ``"answer"``, the terminal's reply to an OSC 52 query; or
    ``"private"``, the application's own copy, pasted because the desktop's
    clipboard could not be read (:meth:`Application.request_clipboard`).
    """

    text: str
    origin: str = "terminal"


@dataclass(frozen=True, slots=True)
class ModifiersEvent(Event):
    """The set of modifier keys held down changed.

    *modifiers* is what is held now -- some of ``ctrl``, ``alt`` and
    ``shift`` -- not what changed.  Only a terminal speaking the kitty keyboard
    protocol reports a bare modifier or a release, so on any other this never
    arrives and :attr:`Application.modifiers` stays empty.  The parser owns
    the state and raises this only when it moves; the application turns it
    into that reactive attribute and dispatches it no further.  See *The held
    modifier: the kitty keyboard protocol* in ``navkit/DESIGN.md``.
    """

    modifiers: frozenset[str] = frozenset()


@dataclass(frozen=True, slots=True)
class FocusEvent(Event):
    """The terminal's window gained (*focused*) or lost the focus.

    Sent by a terminal asked for focus reports (``CSI ? 1004 h``) as
    ``CSI I`` and ``CSI O``.  A terminal that does not know them sends
    nothing, so :attr:`Application.terminal_focused` stays ``None``,
    unknown, rather than guessing.  Like a :class:`ModifiersEvent` a fact
    the application keeps, offered to no widget.
    """

    focused: bool = True


@dataclass(frozen=True, slots=True)
class WakeEvent(Event):
    """Internal: wakes the event loop so it can repaint or shut down."""

@dataclass(frozen=True, slots=True)
class TerminalReplyEvent(Event):
    """The terminal answering a question the application asked it.

    *kind* is which question: ``"graphics"``, the kitty graphics protocol's
    reply (*text* what came between ``ESC _ G`` and ``ESC \\``); ``"da1"``,
    Primary Device Attributes (*params* the numbers after ``CSI ?``);
    ``"cell"``, ``CSI 16 t``'s cell size (*params* height and width in
    pixels).  The application keeps these to itself, the way it keeps a
    :class:`ModifiersEvent`: no widget is offered one.
    """

    kind: str
    params: tuple[int, ...] = ()
    text: str = ""
