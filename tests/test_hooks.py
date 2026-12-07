"""navkit.hooks: named points many subscribers see, none able to break the caller."""

from __future__ import annotations

import asyncio
import threading

import pytest

from navkit.hooks import HOOKS, Hooks, Veto, declare
from navkit.reactive import effect, reactive
from navkit.widget import Widget


@pytest.fixture
def hooks():
    registry = Hooks()
    registry.declare("thing.done", "something happened", what="what")
    registry.declare("thing.do", "something is about to", veto=True, what="what", **{"name": "a name"})
    return registry


def test_an_undeclared_name_is_an_error_where_it_is_made(hooks):
    with pytest.raises(LookupError, match="thing.done"):
        hooks.on("thing.dnoe", lambda call: None)
    with pytest.raises(LookupError):
        hooks.fire("nothing.here")
    with pytest.raises(LookupError):
        asyncio.run(hooks.after("nothing.here"))


def test_a_payload_key_may_be_called_name(hooks):
    seen = []
    hooks.on("thing.do", lambda call: seen.append(call["name"]), phase="before")
    call = asyncio.run(hooks.before("thing.do", name="x", what=1))
    assert seen == ["x"] and not call.vetoed


def test_a_hook_that_cannot_be_refused_has_no_before_phase(hooks):
    with pytest.raises(ValueError, match="cannot be vetoed"):
        hooks.on("thing.done", lambda call: None, phase="before")
    with pytest.raises(ValueError):
        asyncio.run(hooks.before("thing.done"))


def test_redeclaring_the_same_way_is_accepted_and_a_different_way_is_not(hooks):
    hooks.declare("thing.done", "something happened", what="what")
    with pytest.raises(ValueError):
        hooks.declare("thing.done", "something happened", veto=True, what="what")


def test_every_subscriber_sees_it_in_priority_then_registration_order(hooks):
    seen = []
    hooks.on("thing.done", lambda call: seen.append("c"), priority=5)
    hooks.on("thing.done", lambda call: seen.append("a"), priority=-1)
    hooks.on("thing.done", lambda call: seen.append("b"))
    hooks.on("thing.done", lambda call: seen.append("b2"))
    hooks.fire("thing.done", what=1)
    assert seen == ["a", "b", "b2", "c"]


def test_a_handler_failing_does_not_stop_the_others_and_is_reported(hooks):
    seen, failures = [], []
    hooks.error_sink = lambda error, context: failures.append((str(error), context))

    def broken(call):
        raise RuntimeError("boom")

    hooks.on("thing.done", broken, owner="bad")
    hooks.on("thing.done", lambda call: seen.append("ran"), owner="good")
    hooks.fire("thing.done")
    asyncio.run(hooks.after("thing.done"))
    assert seen == ["ran", "ran"]
    assert failures[0][0] == "boom" and "thing.done" in failures[0][1] and "bad" in failures[0][1]


def test_a_failure_with_no_sink_goes_to_logging(hooks, caplog):
    def broken(call):
        raise RuntimeError("boom")

    hooks.on("thing.done", broken)
    with caplog.at_level("ERROR", logger="navkit.hooks"):
        hooks.fire("thing.done")
    assert "thing.done" in caplog.text


def test_a_before_handler_can_veto_and_the_ones_after_it_are_not_asked(hooks):
    asked = []
    hooks.on("thing.do", lambda call: asked.append(1), phase="before", priority=0)
    hooks.on("thing.do", lambda call: call.veto("not today"), phase="before", priority=1, owner="guard")
    hooks.on("thing.do", lambda call: asked.append(3), phase="before", priority=2)
    call = asyncio.run(hooks.before("thing.do", what=1))
    assert call.vetoed and call.reason == "not today" and call.by == "guard"
    assert asked == [1]


def test_raising_veto_does_the_same(hooks):
    def refuse(call):
        raise Veto("no")

    hooks.on("thing.do", refuse, phase="before")
    assert asyncio.run(hooks.before("thing.do")).reason == "no"


def test_a_before_handler_may_change_the_payload_and_the_caller_reads_it_back(hooks):
    def rename(call):
        call.data["what"] = call["what"] + ["extra"]

    hooks.on("thing.do", rename, phase="before")
    call = asyncio.run(hooks.before("thing.do", what=["a"]))
    assert call["what"] == ["a", "extra"] and call.get("missing", 7) == 7 and "what" in call


def test_async_handlers_are_awaited_by_before_and_after(hooks):
    seen = []

    async def before(call):
        await asyncio.sleep(0)
        seen.append("before")
        call.veto("late")

    async def after(call):
        await asyncio.sleep(0)
        seen.append("after")

    hooks.on("thing.do", before, phase="before")
    hooks.on("thing.done", after)

    async def go():
        return await hooks.before("thing.do"), await hooks.after("thing.done")

    asked, _ = asyncio.run(go())
    assert asked.vetoed and seen == ["before", "after"]


def test_fire_schedules_an_async_handler_on_the_running_loop(hooks):
    seen = []

    async def later(call):
        await asyncio.sleep(0)
        seen.append(call["what"])

    hooks.on("thing.done", later)

    async def go():
        hooks.fire("thing.done", what=3)
        assert seen == []  # not run inline
        await asyncio.sleep(0.01)

    asyncio.run(go())
    assert seen == [3]


def test_fire_with_no_loop_drops_an_async_handler_without_a_warning(hooks, recwarn):
    async def later(call):
        raise AssertionError("must not run")

    hooks.on("thing.done", later)
    hooks.fire("thing.done")
    assert not [w for w in recwarn if "never awaited" in str(w.message)]


def test_fire_from_another_thread_is_handed_to_the_loop(hooks):
    where = []
    hooks.on("thing.done", lambda call: where.append(threading.current_thread()))

    async def go():
        hooks.loop = asyncio.get_running_loop()
        worker = threading.Thread(target=lambda: hooks.fire("thing.done"))
        worker.start()
        await asyncio.to_thread(worker.join)
        await asyncio.sleep(0.01)

    main = threading.current_thread()
    asyncio.run(go())
    assert where == [main]


def test_a_subscription_cancels_and_an_owner_is_taken_away_whole(hooks):
    seen = []
    one = hooks.on("thing.done", lambda call: seen.append(1), owner="p")
    hooks.on("thing.done", lambda call: seen.append(2), owner="p")
    hooks.on("thing.do", lambda call: seen.append(3), phase="before", owner="p")
    hooks.on("thing.done", lambda call: seen.append(4), owner="q")
    one.cancel()
    assert hooks.remove_owner("p") == 2
    hooks.fire("thing.done")
    assert seen == [4]
    assert hooks.has("thing.done") and not hooks.has("thing.do")


def test_a_handler_may_unsubscribe_while_the_hook_runs(hooks):
    seen = []

    def once(call):
        seen.append("once")
        sub.cancel()

    sub = hooks.on("thing.done", once)
    hooks.on("thing.done", lambda call: seen.append("other"))
    hooks.fire("thing.done")
    hooks.fire("thing.done")
    assert seen == ["once", "other", "other"]


def test_a_handler_reading_reactive_state_does_not_subscribe_the_effect_that_fired_it(hooks):
    class Thing(Widget):
        a = reactive(0)
        b = reactive(0)

    thing = Thing()
    runs = []
    hooks.on("thing.done", lambda call: runs.append(thing.b))

    def watcher(owner):
        runs.append(("effect", thing.a))
        hooks.fire("thing.done")

    effect(thing, watcher)
    from navkit.reactive import flush_effects

    flush_effects()
    runs.clear()
    thing.b = 5
    flush_effects()
    assert runs == []  # b is not a dependency of the effect
    thing.a = 1
    flush_effects()
    assert runs == [("effect", 1), 5]


def test_the_shared_registry_is_empty_of_subscribers_between_tests():
    import navigator.lib.plugins  # noqa: F401 -- declares Navigator's hooks

    assert HOOKS.declared()
    assert not any(HOOKS.has(name) for name in HOOKS.declared())


def test_every_navigator_hook_is_documented_with_a_payload():
    import navigator.lib.plugins  # noqa: F401

    for name, entry in HOOKS.declared().items():
        assert entry.doc, name
        assert entry.payload, name
        assert all(text for _, text in entry.payload), name
