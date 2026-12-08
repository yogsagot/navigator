"""Hooks: named points in the application that outside code can subscribe to.

An event (``navkit.events``) travels up the widget tree to the one handler that
takes it; a hook is the other thing -- a point that **any number** of
subscribers see, none of them knowing of the others, and none of them able to
break the code that fired it.  A plugin (``navigator.lib.plugins``) is the
reason for it, but nothing here knows of plugins: a subscriber has an *owner*
name, and :meth:`Hooks.remove_owner` takes all of one owner's away.

A hook has a name (``"file.copy"``), declared once, by the layer that fires it,
with :func:`declare`: subscribing to, or firing, a name nobody declared raises,
so a typo is an error where it is made and not a handler that never runs.

There are two **phases**:

``before``
    Asked ahead of something that can be refused: ``await HOOKS.before(name,
    **data)``.  A handler may change ``call.data`` (the caller reads it back)
    and may :meth:`Call.veto` -- or raise :class:`Veto` -- which stops the
    handlers after it, and the caller does not go on.  Only a hook declared
    with ``veto=True`` has this phase.

``after``
    Told once it happened: ``await HOOKS.after(name, **data)`` where the
    caller can wait, or ``HOOKS.fire(name, **data)`` where it cannot (a
    reactive effect, a callback, another thread).  Nothing a handler does
    changes the outcome.

A handler is ``fn(call)``, plain or ``async def`` (an ``async`` one is awaited
by ``before``/``after`` and scheduled by ``fire``).  A handler that raises
anything but :class:`Veto` is logged through :attr:`Hooks.error_sink` and
skipped; the others still run.  **Handlers run on the event loop** while one
runs: ``fire`` from another thread is handed to the loop :attr:`Hooks.loop`
names (Navigator sets it as it starts).  With no loop running -- before the
start, after the end, a test driving a model -- there is nowhere to hand it, and
the handlers run in the thread that fired: Navigator fires nothing from a
thread then, but a test may.
"""

from __future__ import annotations

import asyncio
import inspect
import logging
import threading
from dataclasses import dataclass, field
from typing import Any, Awaitable, Callable

from navkit.reactive import untracked

__all__ = ["Call", "Hooks", "HOOKS", "Subscription", "Veto", "declare", "PHASES"]

#: The two phases a hook can be subscribed to.
PHASES = ("before", "after")

_log = logging.getLogger("navkit.hooks")


class Veto(Exception):
    """Raised by a ``before`` handler to refuse: *reason* is what the caller
    may show."""

    def __init__(self, reason: str = "") -> None:
        super().__init__(reason)
        self.reason = reason


class Call:
    """One firing of a hook, as every handler of it sees it.

    ``data`` holds the payload the caller gave; handlers of a ``before`` phase
    may change it, and the caller reads it back.  ``call["key"]`` and
    ``call.get("key")`` read it too.
    """

    __slots__ = ("name", "phase", "data", "vetoed", "reason", "by")

    def __init__(self, name: str, phase: str, data: dict[str, Any]) -> None:
        self.name = name
        self.phase = phase
        self.data = data
        #: Whether a handler refused (``before`` only), who, and why.
        self.vetoed = False
        self.reason = ""
        self.by = ""

    def veto(self, reason: str = "") -> None:
        """Refuse; the handlers after this one are not asked."""
        raise Veto(reason)

    def __getitem__(self, key: str) -> Any:
        return self.data[key]

    def __contains__(self, key: object) -> bool:
        return key in self.data

    def get(self, key: str, default: Any = None) -> Any:
        """The value *key* has in :attr:`data`, else *default*."""
        return self.data.get(key, default)

    def __repr__(self) -> str:
        return f"<Call {self.name} {self.phase}{' vetoed' if self.vetoed else ''}>"


Handler = Callable[[Call], Any]


@dataclass(eq=False)
class Subscription:
    """What :meth:`Hooks.on` hands back; :meth:`cancel` (or calling it) unsubscribes."""

    hooks: Hooks
    name: str
    phase: str
    fn: Handler
    owner: str = ""
    priority: int = 0
    #: Registration order, which breaks ties between equal priorities.
    serial: int = 0
    errors: int = field(default=0, repr=False)

    def cancel(self) -> None:
        """Unsubscribe; nothing if already gone."""
        self.hooks.off(self)

    __call__ = cancel


@dataclass(frozen=True)
class Declared:
    """A hook's declaration: what it is for, and what it carries."""

    name: str
    doc: str
    veto: bool
    payload: tuple[tuple[str, str], ...]


class Hooks:
    """The registry: declared names, and who is subscribed to each."""

    def __init__(self) -> None:
        self._declared: dict[str, Declared] = {}
        self._subs: dict[tuple[str, str], list[Subscription]] = {}
        self._serial = 0
        self._lock = threading.RLock()
        #: Handlers scheduled by ``fire`` that are still running: held so the
        #: loop does not drop them half done.
        self._running: set[asyncio.Future[Any]] = set()
        #: Where the application's loop is, for ``fire`` from another thread.
        self.loop: asyncio.AbstractEventLoop | None = None
        #: Told of a handler's failure: ``(error, context)``.  The application
        #: points it at ``errors.log``; without one it goes to the logging module.
        self.error_sink: Callable[[BaseException, str], None] | None = None

    # -- declaring -------------------------------------------------------------------------------

    def declare(self, name: str, doc: str, /, *, veto: bool = False, **payload: str) -> None:
        """Make *name* a hook.  *doc* says when it fires; *veto* that it has a
        ``before`` phase; each keyword names a payload key and says what it holds.
        Declaring the same name again, the same way, is accepted -- a module
        imported twice -- and a different way raises."""
        entry = Declared(name, doc, veto, tuple(payload.items()))
        with self._lock:
            known = self._declared.get(name)
            if known is not None and (known.veto, known.payload) != (entry.veto, entry.payload):
                raise ValueError(f"hook {name!r} is already declared differently")
            self._declared[name] = entry

    def declared(self) -> dict[str, Declared]:
        """Every hook there is, by name (a copy)."""
        with self._lock:
            return dict(self._declared)

    def _need(self, name: str) -> Declared:
        try:
            return self._declared[name]
        except KeyError:
            import difflib

            near = difflib.get_close_matches(name, self._declared, n=3)
            hint = f"; did you mean {', '.join(repr(each) for each in near)}?" if near else ""
            raise LookupError(f"no hook named {name!r}{hint}") from None

    # -- subscribing -----------------------------------------------------------------------------

    def on(self, name: str, fn: Handler, *, phase: str = "after", owner: str = "",
           priority: int = 0) -> Subscription:
        """*fn* subscribed to *name*'s *phase*.  Lower *priority* runs first.
        ``LookupError`` for an undeclared name, ``ValueError`` for a ``before``
        phase on a hook that cannot be refused."""
        if phase not in PHASES:
            raise ValueError(f"phase must be one of {PHASES}, not {phase!r}")
        declared = self._need(name)
        if phase == "before" and not declared.veto:
            raise ValueError(f"hook {name!r} cannot be vetoed, so it has no 'before' phase")
        if not callable(fn):
            raise TypeError(f"a hook handler must be callable, not {fn!r}")
        with self._lock:
            self._serial += 1
            sub = Subscription(self, name, phase, fn, owner, priority, self._serial)
            self._subs.setdefault((name, phase), []).append(sub)
        return sub

    def off(self, sub: Subscription) -> None:
        """Remove *sub*; nothing if it is no longer subscribed."""
        with self._lock:
            bucket = self._subs.get((sub.name, sub.phase))
            if bucket and sub in bucket:
                bucket.remove(sub)

    def remove_owner(self, owner: str) -> int:
        """Every subscription *owner* made, gone; how many."""
        gone = 0
        with self._lock:
            for bucket in self._subs.values():
                keep = [sub for sub in bucket if sub.owner != owner]
                gone += len(bucket) - len(keep)
                bucket[:] = keep
        return gone

    def subscribers(self, name: str, phase: str | None = None) -> list[Subscription]:
        """Who is subscribed to *name* (a phase, or both), in the order they run."""
        self._need(name)
        out: list[Subscription] = []
        for each in PHASES if phase is None else (phase,):
            out.extend(self._snapshot(name, each))
        return out

    def clear(self) -> None:
        """Every subscription gone, the declarations kept: for tests, which
        must not leave one test's subscribers to the next."""
        with self._lock:
            self._subs.clear()
        self.loop = None
        self.error_sink = None

    def _snapshot(self, name: str, phase: str) -> list[Subscription]:
        with self._lock:
            bucket = list(self._subs.get((name, phase), ()))
        bucket.sort(key=lambda sub: (sub.priority, sub.serial))
        return bucket

    # -- firing ----------------------------------------------------------------------------------

    def has(self, name: str, phase: str | None = None) -> bool:
        """Whether anyone is subscribed -- for a caller that would work to build a payload."""
        self._need(name)
        with self._lock:
            return any(self._subs.get((name, each)) for each in (PHASES if phase is None else (phase,)))

    async def before(self, name: str, /, **data: Any) -> Call:
        """Ask *name*'s ``before`` handlers.  Look at ``call.vetoed`` and, when
        not, read ``call.data`` back -- a handler may have changed it."""
        declared = self._need(name)
        if not declared.veto:
            raise ValueError(f"hook {name!r} cannot be vetoed, so it is never asked")
        call = Call(name, "before", data)
        for sub in self._snapshot(name, "before"):
            try:
                result = self._invoke(sub, call)
                if inspect.isawaitable(result):
                    await result
            except Veto as veto:
                call.vetoed, call.reason, call.by = True, veto.reason, sub.owner
                break
            except asyncio.CancelledError:
                raise
            except Exception as error:
                self._failed(sub, error)
        return call

    async def after(self, name: str, /, **data: Any) -> Call:
        """Tell *name*'s ``after`` handlers, awaiting each in turn."""
        self._need(name)
        call = Call(name, "after", data)
        for sub in self._snapshot(name, "after"):
            try:
                result = self._invoke(sub, call)
                if inspect.isawaitable(result):
                    await result
            except asyncio.CancelledError:
                raise
            except Exception as error:
                self._failed(sub, error)
        return call

    def fire(self, name: str, /, **data: Any) -> Call:
        """Tell *name*'s ``after`` handlers from code that cannot wait: plain
        handlers run now; an ``async`` one is scheduled on the loop.  From
        another thread the whole firing is handed to :attr:`loop`."""
        self._need(name)
        call = Call(name, "after", data)
        try:
            running = asyncio.get_running_loop()
        except RuntimeError:
            running = None
        if running is None and self.loop is not None and self.loop.is_running():
            if self._snapshot(name, "after"):
                self.loop.call_soon_threadsafe(self._dispatch, call)
            return call
        self._dispatch(call, running)
        return call

    def _dispatch(self, call: Call, loop: asyncio.AbstractEventLoop | None = None) -> None:
        if loop is None:
            try:
                loop = asyncio.get_running_loop()
            except RuntimeError:
                loop = None
        for sub in self._snapshot(call.name, "after"):
            try:
                result = self._invoke(sub, call)
            except Exception as error:
                self._failed(sub, error)
                continue
            if inspect.isawaitable(result):
                if loop is None:
                    # Nothing to run it on (a test with no loop): not left unawaited.
                    close = getattr(result, "close", None)
                    if close is not None:
                        close()
                    continue
                self._schedule(loop, sub, result)

    def _schedule(self, loop: asyncio.AbstractEventLoop, sub: Subscription, awaitable: Awaitable[Any]) -> None:
        async def run() -> None:
            try:
                await awaitable
            except asyncio.CancelledError:
                raise
            except Exception as error:
                self._failed(sub, error)

        task = loop.create_task(run())
        self._running.add(task)
        task.add_done_callback(self._running.discard)

    @staticmethod
    def _invoke(sub: Subscription, call: Call) -> Any:
        """*sub*'s handler called with *call*, **outside** any reactive
        computation: a hook fired from an effect (a panel's rescan) must not
        come to depend on what a handler happens to read."""
        with untracked():
            return sub.fn(call)

    def _failed(self, sub: Subscription, error: BaseException) -> None:
        sub.errors += 1
        self.report(error, f"hook {sub.name} ({sub.phase}) handler of {sub.owner or 'unnamed'}")

    def report(self, error: BaseException, context: str) -> None:
        """*error*, which an outside party's code raised, told to
        :attr:`error_sink` (``errors.log``), or logged: never raised on."""
        sink = self.error_sink
        if sink is not None:
            try:
                sink(error, context)
                return
            except Exception:
                pass
        _log.error("%s failed", context, exc_info=error)


#: The one registry.
HOOKS = Hooks()


def declare(name: str, doc: str, /, *, veto: bool = False, **payload: str) -> None:
    """:meth:`Hooks.declare` on :data:`HOOKS`."""
    HOOKS.declare(name, doc, veto=veto, **payload)
