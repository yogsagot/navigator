"""Observable attributes and the bindings between them.

A reactive attribute looks like an ordinary attribute but remembers who read
it.  Assigning one marks every attribute derived from it out of date; the next
read recomputes exactly those that are actually needed.  So a value is never
stale, and never recomputed more often than it is used.

Two declarations cover everything a widget class needs::

    class Panel(Widget):
        cursor = reactive(0)
        entries = reactive(factory=list)

        @computed
        def selected(self) -> DirEntry | None:
            return self.entries[self.cursor] if self.entries else None

and assigning a :func:`bind` expression covers what markup needs, where the
expression belongs to a single *instance* rather than to the class::

    panel.width = bind(lambda w: w.parent.width // 2)

Dependencies are discovered by running the expression and noting what it read,
so nothing is ever declared twice and a conditional expression subscribes only
to the branch it actually took.

The propagation is push-pull.  A write eagerly walks the graph marking
dependents stale -- cheap, and it stops at anything already marked -- but
recomputes nothing.  Values are recomputed lazily on read and memoised, which
makes the system glitch-free by construction: a diamond-shaped dependency is
recomputed once, from inputs that are all final, and no observer can catch it
half updated.  That is the same discipline the event loop uses one layer up,
where a whole batch of events is dispatched before a single frame is painted.

Impure reactions -- rescanning a directory when a path changes -- cannot wait
to be read, so they are :func:`effect` nodes: the only eager part of the graph.
They are queued on write and drained by the application between dispatching a
batch of events and painting the frame, never during a paint.

Two rules the rest of the project has to live with:

* An object carrying reactive attributes needs a ``__dict__``, because that is
  where its cells live.  :class:`~navkit.style.Style` and other slotted value
  types therefore cannot host them -- which is right, they are values.
* A collection has to be *replaced* to count as changed.  Mutating a list in
  place and assigning it back over itself changes nothing observable, because
  the equality guard sees the same object.  Build a new list instead.
"""

from __future__ import annotations

import contextlib
import itertools
import sys
import types
import typing
import weakref
from collections.abc import Callable, Iterator, Mapping
from enum import IntEnum
from typing import Any, Generic, TypeVar, overload

T = TypeVar("T")

#: Where an object's cells live in its ``__dict__``.
_CELLS = "_reactive_cells"
#: Where an object's effects live, so they last exactly as long as it does.
_EFFECTS = "_reactive_effects"

#: Hands out the declaration order that decides how a flush is sequenced.
_order = itertools.count()


class ReactiveError(RuntimeError):
    """The reactive graph was used in a way that cannot be made to work."""


class CycleError(ReactiveError):
    """A value depends on itself, directly or through other values."""


class ReactiveTypeError(ReactiveError, TypeError):
    """A value contradicts the type its attribute was declared with.

    Both bases are deliberate: it is a misuse of the reactive layer, and it
    is a type error, so either ``except`` catches it.
    """


class _State(IntEnum):
    """How much a cell knows about whether its value is still good.

    ``CHECK`` is the interesting one: a source further upstream changed, but
    something in between may have absorbed the change by recomputing to an
    equal value, so this cell has to ask before it recomputes.
    """

    CLEAN = 0
    CHECK = 1
    DIRTY = 2


def _equal(old: object, new: object) -> bool:
    """True if replacing *old* with *new* changes nothing observable.

    Identity is checked first, which is also why a list mutated in place and
    then assigned back looks unchanged; pass ``equal=`` if a type needs other
    treatment.  A comparison that refuses to produce a bool counts as a
    change, because guessing the other way loses updates silently.
    """
    if old is new:
        return True
    try:
        return bool(old == new)
    except Exception:
        return False


# -- the tracking stack -------------------------------------------------------

#: The cells currently being computed, innermost last.  ``None`` marks an
#: :func:`untracked` region, which hides the frames below it from reads.
_stack: list[_Cell | None] = []


@contextlib.contextmanager
def untracked() -> Iterator[None]:
    """Read reactive attributes without subscribing to them.

    Nests: the marker is pushed and popped like any other frame, so a tracked
    computation resumes tracking once the region ends.  It grants no licence
    to write -- a computed is still pure inside one.
    """
    _stack.append(None)
    try:
        yield
    finally:
        _stack.pop()


def _reader() -> _Cell | None:
    """The cell a read should be attributed to, if any."""
    return _stack[-1] if _stack else None


def _check_writable(cell: _Cell) -> None:
    """Refuse a write made from inside a computed.

    Computeds have to be pure: they are recomputed at unpredictable moments,
    including in the middle of composing a frame, so a computed that assigns
    would turn painting into a source of state changes.  Effects exist for
    exactly that job and are allowed to write.
    """
    for frame in reversed(_stack):
        if frame is not None and not frame.writable:
            raise ReactiveError(
                f"{frame.label} is computed and may not assign {cell.label}"
            )


# -- cells --------------------------------------------------------------------


class _Cell:
    """One observable value belonging to one object.

    A cell with no ``compute`` is a source: it holds whatever was assigned to
    it.  Give it a ``compute`` -- at class level with :func:`computed`, or per
    instance with :func:`bind` -- and it derives its value instead.  The two
    are deliberately the same object, because attaching a binding to a plain
    attribute at runtime is what markup needs to do.
    """

    #: Computeds may not assign reactive attributes; effects may.
    writable = False

    __slots__ = (
        "__weakref__",
        "compute",
        "computing",
        "deps",
        "equal",
        "error",
        "name",
        "owner",
        "state",
        "subscribers",
        "value",
        "version",
        "yielding",
    )

    def __init__(
        self,
        owner: object,
        name: str,
        *,
        value: Any = None,
        compute: Callable[[Any], Any] | None = None,
        equal: Callable[[Any, Any], bool] | None = None,
    ):
        self.name = name
        self.owner = weakref.ref(owner)
        self.value = value
        self.error: BaseException | None = None
        self.version = 0
        self.state = _State.DIRTY if compute is not None else _State.CLEAN
        self.compute = compute
        self.equal = equal or _equal
        self.deps: dict[_Cell, int] = {}
        # Weak, so a widget dropped from the tree is not kept alive by
        # whatever it used to derive its geometry from.
        self.subscribers: weakref.WeakSet[_Cell] = weakref.WeakSet()
        self.computing = False
        #: Whether an assigned value replaces the binding rather than being
        #: refused -- see :func:`bind`'s *yielding*.
        self.yielding = False

    @property
    def label(self) -> str:
        """How this cell names itself in an error message."""
        owner = self.owner()
        return f"{type(owner).__name__}.{self.name}" if owner else self.name

    def __repr__(self) -> str:
        return f"<cell {self.label}>"

    # -- reading --------------------------------------------------------------

    def get(self) -> Any:
        """Return the current value, subscribing whoever is asking."""
        self._validate()
        reader = _reader()
        if reader is not None and reader is not self:
            reader.deps[self] = self.version
            self.subscribers.add(reader)
        if self.error is not None:
            raise self.error
        return self.value

    def _validate(self) -> None:
        """Bring the value up to date, doing as little work as possible."""
        if self.compute is None or self.state is _State.CLEAN:
            return
        if self.computing:
            raise CycleError(f"{self.label} depends on itself")
        if self.state is _State.CHECK:
            # Something upstream moved, but perhaps not in a way that reaches
            # here: ask every dependency for its version before deciding to
            # run the expression again.
            for dep, seen in list(self.deps.items()):
                dep._validate()
                if dep.version != seen:
                    break
            else:
                self.state = _State.CLEAN
                return
        self._recompute()

    def _recompute(self) -> None:
        owner = self.owner()
        if owner is None or self.compute is None:
            self.state = _State.CLEAN
            return

        previous, self.deps = self.deps, {}
        self.computing = True
        _stack.append(self)
        value: Any = None
        error: BaseException | None = None
        try:
            value = self.compute(owner)
        except CycleError:
            raise
        except Exception as exc:
            # Cached rather than raised here, so the failure surfaces at every
            # read and the cell can recover on its own -- see below.
            error = exc
        finally:
            _stack.pop()
            self.computing = False
            # Dependencies are rediscovered on every run, so an expression
            # that stopped reading something stops hearing about it.  The ones
            # found before an exception are kept, which is what lets a failed
            # computed recover once the input it was missing arrives.
            for dep in previous:
                if dep not in self.deps:
                    dep.subscribers.discard(self)

        changed = (
            error is not None
            or self.error is not None
            or not self.equal(self.value, value)
        )
        self.value = value
        self.error = error
        self.state = _State.CLEAN
        if changed:
            self.version += 1

    # -- writing --------------------------------------------------------------

    def set(self, value: Any) -> None:
        """Assign a new value.  Refused while a binding is driving this cell."""
        _check_writable(self)
        if self.compute is not None:
            raise ReactiveError(
                f"{self.label} is bound to an expression; call "
                f"unbind() first if you mean to take it over"
            )
        if self.error is None and self.equal(self.value, value):
            return
        self.value = value
        self.error = None
        self.version += 1
        self.notify()

    def notify(self) -> None:
        """Mark everything derived from this cell as needing a second look."""
        pending: list[tuple[_Cell, _State]] = [(self, _State.DIRTY)]
        while pending:
            cell, mark = pending.pop()
            for sub in list(cell.subscribers):
                if sub.state >= mark:
                    # Already at least this suspicious, and so is everything
                    # below it -- which is what keeps a burst of writes cheap.
                    continue
                was_clean = sub.state is _State.CLEAN
                sub.state = mark
                sub.schedule()
                if was_clean:
                    pending.append((sub, _State.CHECK))
        with untracked():
            # Untracked because the repaint hook walks the parent chain, and
            # that chain is itself reactive: an effect that assigns must not
            # end up subscribed to the ancestry of whatever it assigned.
            owner = self.owner()
            changed = getattr(owner, "_reactive_changed", None)
            if changed is not None:
                changed(self.name)

    def schedule(self) -> None:
        """Ask to be re-run.  Only effects need to; values wait to be read."""

    def unlink(self) -> None:
        """Detach from the graph, keeping whatever value was last computed."""
        for dep in self.deps:
            dep.subscribers.discard(self)
        self.deps.clear()
        self.compute = None
        self.yielding = False
        self.state = _State.CLEAN


class Effect(_Cell):
    """A reaction that has to happen whether or not anybody reads a value.

    Effects are the only eager part of the graph.  They are queued when a
    dependency changes and run at a point the application chooses -- between
    dispatching a batch of events and painting the frame -- so the work they
    do, rescanning a directory or clamping a scroll position, never happens in
    the middle of a repaint.
    """

    writable = True

    __slots__ = ("order", "scheduled", "scheduler")

    def __init__(
        self,
        owner: object,
        name: str,
        function: Callable[[Any], Any],
        scheduler: Scheduler,
    ):
        super().__init__(owner, name, compute=function)
        self.order = next(_order)
        self.scheduled = False
        self.scheduler = scheduler

    def schedule(self) -> None:
        if self.computing:
            # An effect that assigns something it also reads -- clamping a
            # cursor against the list it just rebuilt -- would otherwise wake
            # itself for ever.  Its own writes are part of the run it is in.
            return
        if not self.scheduled and self.compute is not None and self.owner():
            self.scheduled = True
            self.scheduler.add(self)

    def run(self) -> None:
        """Re-run the reaction now, letting any failure reach the caller."""
        self.scheduled = False
        self._validate()
        if self.error is not None:
            error, self.error = self.error, None
            raise error

    def dispose(self) -> None:
        """Stop reacting.  Safe to call more than once."""
        self.scheduled = False
        self.unlink()


# -- the scheduler ------------------------------------------------------------


class Scheduler:
    """Collects effects whose dependencies changed and drains them in order.

    Within one flush effects run in the order they were declared, which is how
    a panel says "clamp the cursor, then clamp the scroll" simply by declaring
    them that way round.  An effect queued by another effect runs in the next
    pass of the same flush, so one batch of events settles completely before
    the frame is composed.
    """

    def __init__(self, *, max_passes: int = 100):
        self.max_passes = max_passes
        #: Set by the application, so a reaction queued while the loop is
        #: parked on the event queue still gets a chance to run.
        self.wake: Callable[[], None] | None = None
        self._pending: list[tuple[int, weakref.ref[Effect]]] = []

    @property
    def pending(self) -> bool:
        """True if there is queued work waiting for :meth:`flush`."""
        return bool(self._pending)

    def add(self, effect: Effect) -> None:
        """Queue *effect* to run, by its order, and wake the loop."""
        self._pending.append((effect.order, weakref.ref(effect)))
        if self.wake is not None:
            self.wake()

    def flush(self) -> None:
        """Run every queued effect, and everything they queue in turn."""
        for _ in range(self.max_passes):
            if not self._pending:
                return
            batch, self._pending = sorted(self._pending), []
            for index, (_, reference) in enumerate(batch):
                reaction = reference()
                if reaction is not None and reaction.scheduled:
                    try:
                        reaction.run()
                    except BaseException:
                        # The rest of the batch is still marked scheduled,
                        # so it would never be queued again: put it back,
                        # for an application that reports the failure and
                        # carries on to flush it next turn.
                        self._pending.extend(batch[index + 1:])
                        raise
        raise CycleError(
            "effects kept rescheduling each other; one of them is probably "
            "assigning something it also reads"
        )

    def clear(self) -> None:
        """Drop queued work without running it.  Tests use this to isolate."""
        for _, reference in self._pending:
            reaction = reference()
            if reaction is not None:
                reaction.scheduled = False
        self._pending.clear()


#: The scheduler effects use unless they are given another one.  The
#: application drains this between dispatching events and painting.
SCHEDULER = Scheduler()


def flush_effects(scheduler: Scheduler | None = None) -> None:
    """Run every effect waiting to react."""
    (scheduler or SCHEDULER).flush()


# -- declarations -------------------------------------------------------------


def _store(obj: object) -> dict[str, Any]:
    """The ``__dict__`` of *obj*, with a better error when there is none."""
    try:
        return obj.__dict__
    except AttributeError:
        raise ReactiveError(
            f"{type(obj).__name__} has no __dict__, so it cannot carry "
            f"reactive attributes; drop its __slots__ or give it one"
        ) from None


def _cells(obj: object) -> dict[str, _Cell]:
    """The cell store belonging to *obj*, created on first use."""
    store = _store(obj)
    cells = store.get(_CELLS)
    if cells is None:
        cells = store[_CELLS] = {}
    return cells


# -- declared types -----------------------------------------------------------


class _Unknown:
    """No type could be determined, which is not the same as no constraint.

    ``Any`` is an answer -- the author said this attribute takes anything.
    This is the absence of one: an attribute with no annotation, or one whose
    annotation names something that does not exist at run time, such as an
    import made only under ``TYPE_CHECKING``.  Both go unchecked, and a
    consumer that cares about the difference can still tell them apart.
    """

    __slots__ = ()

    def __repr__(self) -> str:
        return "UNKNOWN"


#: See :class:`_Unknown`.
UNKNOWN = _Unknown()

#: "Not asked yet", distinct from every answer including ``None``.
_MISSING: Any = object()


def _resolve_annotation(raw: Any, module: str, local: Mapping[str, Any]) -> Any:
    """One annotation, resolved, or :data:`UNKNOWN` if it cannot be.

    Resolved *one at a time* and never through :func:`typing.get_type_hints`,
    which is all-or-nothing: a single name it cannot see -- ``Widget``'s
    ``_application``, whose ``Application`` is imported only under
    ``TYPE_CHECKING`` to break a cycle -- would take every other annotation
    on the class down with it.

    *local* carries the class being defined, because ``from __future__ import
    annotations`` turns ``parent: Widget | None`` into a string that has to be
    evaluated, and the module global may not be bound yet when it is.
    """
    if raw is None:
        return UNKNOWN
    if not isinstance(raw, str):
        return raw
    found = sys.modules.get(module)
    try:
        return eval(raw, vars(found) if found is not None else {}, dict(local))
    except Exception:
        # A name that does not exist at run time is a fact about the
        # annotation, not an error: the attribute is simply unchecked.
        return UNKNOWN


def runtime_type(annotation: Any) -> Any:
    """What :func:`isinstance` can be given for *annotation*, or ``None``.

    ``None`` means "nothing to check" -- :data:`UNKNOWN`, ``Any``, or a form
    too clever to erase.  Everything else comes back as a type or a tuple of
    them, which is what ``isinstance`` takes.

    The erasure is deliberately shallow.  ``frozenset[str]`` becomes
    ``frozenset``: the container is checked and the elements are not, because
    checking them would mean walking every collection on every write.  A union
    becomes the tuple of its arms, so ``Stylesheet | None`` accepts both --
    note that the arms are erased individually rather than the union being
    handed to ``isinstance`` whole, which works for ``X | Y`` but not for
    ``Optional[X]`` or for a union with a parameterised arm.
    """
    if annotation is UNKNOWN or annotation is Any:
        return None
    if annotation is None:
        return type(None)
    if isinstance(annotation, typing.TypeAliasType):
        # PEP 695: ``type Color = int | tuple[int, int, int]``.
        return runtime_type(annotation.__value__)
    origin = typing.get_origin(annotation)
    if origin in (types.UnionType, typing.Union):
        arms = [runtime_type(arm) for arm in typing.get_args(annotation)]
        if any(arm is None for arm in arms):
            # One arm unconstrained leaves the whole union unconstrained.
            return None
        flat: list[type] = []
        for arm in arms:
            flat.extend(arm if isinstance(arm, tuple) else (arm,))
        return tuple(flat)
    if origin is not None:
        return origin if isinstance(origin, type) else None
    return annotation if isinstance(annotation, type) else None


def _type_name(annotation: Any) -> str:
    """How a declared type names itself in an error message."""
    if isinstance(annotation, type):
        return annotation.__name__
    return str(annotation).replace("typing.", "")


class Declaration:
    """What the class-level declarations have in common.

    Public because it is an extension point rather than an implementation
    detail: the markup layer subclasses it to declare an *alias*, an attribute
    that forwards to one on another widget.  The contract a subclass takes on
    is one method -- :meth:`cell` may be overridden to answer for a cell the
    declaration does not own, and every other path here funnels through it, so
    reads, writes, ``bind()``, ``unbind()``, ``is_bound()`` and ``peek()``
    follow without being told.  See *Aliases* in ``navml/DESIGN.md``.


    A declaration is shared by every instance and holds nothing that changes;
    everything mutable lives in the per-instance cell it hands out.  Keeping
    those apart is the whole reason two panels can have different widths.

    It also carries the attribute's *declared type*, taken from the annotation
    written beside it -- ``width: int = reactive(0)``.  Resolving one costs
    some hundred times what checking a value against it does, so both the type
    and its erased form are worked out once, lazily, and kept.
    """

    name: str
    equal: Callable[[Any, Any], bool] | None
    #: The class whose body this declaration appeared in, kept so the
    #: annotation written beside it can be found again.
    declaring_class: type | None = None
    _type: Any = _MISSING
    _check: Any = _MISSING

    def __set_name__(self, owner: type, name: str) -> None:
        self.name = name
        self.declaring_class = owner

    @property
    def type(self) -> Any:
        """The type this attribute was declared with, or :data:`UNKNOWN`.

        Resolved on first ask rather than in :meth:`__set_name__`, which runs
        while the class body is still being executed -- ``parent: Widget |
        None`` cannot be evaluated there, because ``Widget`` is precisely what
        is being defined.
        """
        if self._type is _MISSING:
            self._type = self._resolve_type()
        return self._type

    @property
    def check(self) -> Any:
        """The declared type as :func:`isinstance` takes it, or ``None``."""
        if self._check is _MISSING:
            self._check = runtime_type(self.type)
        return self._check

    def _resolve_type(self) -> Any:
        """The annotation written beside this declaration.

        The search starts at the class that declared the attribute and walks
        its bases, so a subclass that re-declares an attribute without
        annotating it inherits the type rather than losing it -- the same way
        attribute lookup itself behaves.
        """
        cls = self.declaring_class
        if cls is None:
            return UNKNOWN
        for klass in cls.__mro__:
            raw = klass.__dict__.get("__annotations__", {}).get(self.name)
            if raw is not None:
                return _resolve_annotation(
                    raw, klass.__module__, {klass.__name__: klass}
                )
        return UNKNOWN

    def verify(self, obj: object, value: Any) -> None:
        """Raise if *value* contradicts the type this attribute declares.

        Silent for an attribute that declared nothing to contradict: no
        annotation, one that names something absent at run time, or ``Any``.
        Opting out is therefore the same act as never opting in, which is why
        there is no flag for it.
        """
        check = self.check
        if check is not None and not isinstance(value, check):
            raise ReactiveTypeError(
                f"{type(obj).__name__}.{self.name} is declared "
                f"{_type_name(self.type)}; {type(value).__name__} was assigned"
            )

    def cell(self, obj: object) -> _Cell:
        """The cell holding this declaration's value on *obj*, made on first use."""
        cells = _cells(obj)
        cell = cells.get(self.name)
        if cell is None:
            cell = cells[self.name] = self.make(obj)
        return cell

    def make(self, obj: object) -> _Cell:
        """A new cell for *obj*; each kind of declaration makes its own."""
        raise NotImplementedError


#: The name this was called before it was an extension point.  Kept because
#: the expression-compiler prototype in ``navml/DESIGN.md`` imports it.
_Declaration = Declaration


class Reactive(Declaration, Generic[T]):
    """An attribute that reports its reads and its writes.

    A write is checked against the type the attribute was declared with, and
    :class:`ReactiveTypeError` refuses one that contradicts it.  The check
    guards the boundary where a value enters the graph from outside, so an
    attribute that declared no type takes anything -- see :meth:`verify` --
    and a value a bound expression *computed* is not checked at all, since it
    was derived from values that were.
    """

    def __init__(
        self,
        default: T | None = None,
        *,
        factory: Callable[[], T] | None = None,
        equal: Callable[[T, T], bool] | None = None,
    ):
        self.name = "<reactive>"
        self.default = default
        self.factory = factory
        self.equal = equal

    def make(self, obj: object) -> _Cell:
        """A cell holding the default (or the factory's fresh value) for *obj*."""
        value = self.factory() if self.factory is not None else self.default
        return _Cell(obj, self.name, value=value, equal=self.equal)

    @overload
    def __get__(self, obj: None, objtype: type | None = None) -> Reactive[T]: ...

    @overload
    def __get__(self, obj: object, objtype: type | None = None) -> T: ...

    def __get__(self, obj: object | None, objtype: type | None = None) -> Any:
        if obj is None:
            return self
        return self.cell(obj).get()

    def __set__(self, obj: object, value: T | Binding) -> None:
        if isinstance(value, Binding):
            self._bind(obj, value)
            return
        cell = self.cell(obj)
        if cell.yielding:
            cell.unlink()
        if cell.compute is None:
            # A bound cell refuses every value alike, so which one this was
            # does not arise yet: let set() say the attribute is bound, since
            # correcting the type would not make the assignment legal.
            self.verify(obj, value)
        cell.set(value)

    def _bind(self, obj: object, binding: Binding) -> None:
        """Drive this attribute from *binding*'s expression from now on.

        The expression is not run here and what it will produce is unknown, so
        there is nothing to check; neither is the value it later computes.
        """
        cell = self.cell(obj)
        _check_writable(cell)
        cell.unlink()
        cell.compute = binding.expression
        cell.yielding = binding.yielding
        cell.equal = binding.equal or self.equal or _equal
        cell.state = _State.DIRTY
        cell.notify()


class Computed(Declaration, Generic[T]):
    """An attribute derived from other reactive attributes."""

    def __init__(
        self,
        function: Callable[[Any], T],
        *,
        equal: Callable[[T, T], bool] | None = None,
    ):
        self.function = function
        self.equal = equal
        self.name = getattr(function, "__name__", "<computed>")
        self.__doc__ = function.__doc__

    def make(self, obj: object) -> _Cell:
        """A cell that computes its value from the function on *obj*."""
        return _Cell(obj, self.name, compute=self.function, equal=self.equal)

    @overload
    def __get__(self, obj: None, objtype: type | None = None) -> Computed[T]: ...

    @overload
    def __get__(self, obj: object, objtype: type | None = None) -> T: ...

    def __get__(self, obj: object | None, objtype: type | None = None) -> Any:
        if obj is None:
            return self
        return self.cell(obj).get()

    def __set__(self, obj: object, value: T) -> None:
        raise AttributeError(
            f"{type(obj).__name__}.{self.name} is computed; assign what it "
            f"derives from, or declare it reactive and assign a bind() "
            f"expression"
        )


def reactive(
    default: T | None = None,
    *,
    factory: Callable[[], T] | None = None,
    equal: Callable[[T, T], bool] | None = None,
) -> Any:
    """Declare an observable attribute.

    Give *factory* rather than *default* for a mutable value, so instances do
    not end up sharing one.  *equal* decides what counts as a change; the
    default compares with ``==`` and treats an unchanged value as no event.
    """
    return Reactive(default, factory=factory, equal=equal)


def computed(
    function: Callable[[Any], T] | None = None,
    *,
    equal: Callable[[T, T], bool] | None = None,
) -> Any:
    """Declare an attribute derived from others, as a decorator or a call.

    The expression must be pure: it is re-run whenever something it read has
    changed and somebody asks for the result, which may be in the middle of
    painting a frame.
    """
    if function is None:
        return lambda fn: Computed(fn, equal=equal)
    return Computed(function, equal=equal)


def declarations(cls: type) -> Mapping[str, Declaration]:
    """Every reactive attribute *cls* declares, inherited ones included.

    Maps each name to its declaration rather than returning bare names, which
    is what tells a :class:`Reactive` and a :class:`Computed` apart::

        writable = {n for n, d in declarations(cls).items()
                    if not isinstance(d, Computed)}

    A code generator needs both, and for opposite reasons: a reactive
    attribute is one markup may bind, and a computed one is one it may *not*,
    because :meth:`Computed.__set__` refuses a binding.  Reporting only the
    first would leave the second to fail at the first paint instead of when
    the document is compiled.

    An override wins over the declaration it shadows, exactly as attribute
    lookup does: ``cls.__mro__`` runs most-derived first and the first name
    seen is the one kept.

    Distinct from :attr:`navkit.widget.Widget.style_declarations`, which
    holds the *stylesheet* declarations that cascaded onto one widget.  That
    property carries the longer name because of this function: one is the
    reactive surface a class declares, the other is what a sheet said about
    an instance.
    """
    found: dict[str, Declaration] = {}
    for klass in cls.__mro__:
        for name, value in vars(klass).items():
            if isinstance(value, Declaration):
                found.setdefault(name, value)
    return found


# -- runtime bindings ---------------------------------------------------------


def _declaration(obj: object, attribute: Any) -> Declaration:
    """The declaration *attribute* refers to, checked against *obj*'s class.

    The attribute is named by the class attribute itself -- ``Widget.width``,
    which is the declaration object -- rather than by a string, so the editor
    can complete it and a rename carries it along.
    """
    if not isinstance(attribute, Declaration):
        raise ReactiveError(f"{attribute!r} is not a reactive attribute")
    if getattr(type(obj), attribute.name, None) is not attribute:
        raise ReactiveError(
            f"{type(obj).__name__} does not declare {attribute.name}"
        )
    return attribute


def _bindable(obj: object, attribute: Any) -> Declaration:
    """The declaration *attribute* refers to, refusing a computed.

    A computed is never *bound* in the sense :func:`unbind` and
    :func:`is_bound` ask about.  Its cell carries a ``compute`` because that
    is what a computed is, not because an expression was assigned to this one
    instance -- so ``is_bound`` would answer True for every computed ever
    declared, and ``unbind`` would unlink the cell and leave it frozen at
    whatever it last returned, deaf to its sources for good.

    The check is against ``Computed`` rather than for ``Reactive``, so that a
    declaration subclassed outside this module -- which is what the markup
    layer does, see ``navkit/DESIGN.md`` -- is still bindable.
    """
    declaration = _declaration(obj, attribute)
    if isinstance(declaration, Computed):
        raise ReactiveError(
            f"{type(obj).__name__}.{declaration.name} is computed, not bound; "
            f"it derives from a function on the class, so there is no "
            f"binding on this instance to report or take away"
        )
    return declaration


class Binding:
    """An expression on its way to a reactive attribute.

    Assigning one is how a binding is installed: the descriptor recognises it
    and drives the attribute from the expression instead of storing it as a
    value.  Assigned to anything that is not reactive there is no descriptor
    to notice, so it is simply stored -- which is what its repr is written to
    make obvious.
    """

    __slots__ = ("equal", "expression", "yielding")

    def __init__(
        self,
        expression: Callable[[Any], Any],
        equal: Callable[[Any, Any], bool] | None = None,
        yielding: bool = False,
    ):
        self.expression = expression
        self.equal = equal
        self.yielding = yielding

    def owned_by(self, owner: object) -> Binding:
        """A copy whose expression is always called with *owner*.

        ``bind()``'s convention is that an expression's one argument is the
        object that owns the attribute, and there is one place where those two
        are not the same object: an attribute that *forwards* to another
        widget's.  The expression was written against the forwarding object
        and would otherwise be handed the target -- which usually has an
        attribute of that name too, so nothing raises and the wrong number is
        computed for ever.  That is the worst shape a binding failure takes,
        which is why the copy is navkit's to hand out rather than something
        each caller improvises.

        The expression is lifted into a local first: closing over ``self``
        while the caller rebinds the name on the same line gives a wrapper
        that finds itself at call time and recurses.  ``equal`` comes along,
        because the copy replaces the original at the cell.
        """
        expression = self.expression
        return Binding(
            lambda _target: expression(owner), self.equal, self.yielding
        )

    def __repr__(self) -> str:
        return f"<unassigned binding {self.expression!r}>"


def bind(
    expression: Callable[[Any], Any],
    *,
    equal: Callable[[Any, Any], bool] | None = None,
    yielding: bool = False,
) -> Any:
    """An expression for a reactive attribute to follow, assigned to it::

        widget.width = bind(lambda w: w.parent.width // 2)

    This is the per-instance half of the system, and the one markup compiles
    to: ``width: parent.width // 2`` becomes a binding on that one widget, not
    a declaration on its class.  The expression is called with the object that
    owns the attribute and is not run until the value is read.

    Assigning another one replaces the expression, but a plain value while a
    binding is live is an error rather than a silent override -- call
    :func:`unbind` to take the attribute back by hand.

    A *yielding* binding is the exception: a default rather than a rule, which
    an assigned value replaces.  Markup's translated captions are bound that
    way -- ``text: "Cancel"`` follows the language, and a handler that sets
    the button's text to something else simply has.
    """
    return Binding(expression, equal, yielding)


def unbind(obj: object, attribute: Any) -> None:
    """Detach the binding on *attribute*, keeping the value it last produced."""
    cell = _bindable(obj, attribute).cell(obj)
    with untracked(), contextlib.suppress(Exception):
        cell._validate()
    cell.error = None
    cell.unlink()


def is_bound(obj: object, attribute: Any) -> bool:
    """True if *attribute* currently derives its value from an expression."""
    return _bindable(obj, attribute).cell(obj).compute is not None


def peek(obj: object, attribute: Any) -> Any:
    """Read *attribute* without subscribing to it.

    What an effect uses to look at the value it is about to assign, so that
    assigning does not wake it up again.
    """
    with untracked():
        return getattr(obj, _declaration(obj, attribute).name)


def effect(
    obj: object,
    function: Callable[[Any], Any],
    *,
    immediate: bool = True,
    scheduler: Scheduler | None = None,
) -> Effect:
    """React to changes with something a computed is not allowed to do.

    *function* is called with *obj* and may assign reactive attributes, read
    the filesystem, or anything else with a side effect.  It runs once now --
    which is also how its dependencies are discovered -- and afterwards
    whenever one of them changes, at the next flush rather than immediately.

    The returned handle can be disposed; until then the effect lives exactly
    as long as *obj* does.
    """
    name = getattr(function, "__name__", "<effect>")
    reaction = Effect(obj, name, function, scheduler or SCHEDULER)
    _store(obj).setdefault(_EFFECTS, []).append(reaction)
    if immediate:
        reaction.run()
    else:
        reaction.schedule()
    return reaction


def dispose_effects(obj: object) -> int:
    """Stop every effect registered on *obj*.  Returns how many there were.

    The counterpart of calling :func:`effect` without keeping the handle.  An
    effect is eager, so one whose expression stops making sense -- a widget
    reading ``self.parent.width`` after it was detached -- does not wait to be
    read before it fails: it is queued by the very write that broke it and
    raises at the next flush.  Disposing them is how an owner that is going
    out of use stops that, and it is what
    :meth:`navkit.widget.Widget.remove` does on its way out.

    The list is cleared as well as disposed, so an owner that is put back to
    work registers a fresh set rather than accumulating dead ones.
    """
    reactions = _store(obj).pop(_EFFECTS, None) or []
    for reaction in reactions:
        reaction.dispose()
    return len(reactions)
