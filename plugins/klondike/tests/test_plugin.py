"""The plugin in Navigator: ≡'s entry deals, the stock draws, cards are picked up and put down by keys and by
the mouse, a double click sends one up, the end is counted in the record, an abandoned deal as played."""

from __future__ import annotations

from conftest import PACKAGE

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app


def _window(app):
    return next((w for w in app.shell.desktop.windows() if type(w).__name__ == "KlondikeWindow"), None)


def _box(app, name):
    modal = app.modal
    return modal if modal is not None and type(modal).__name__ == name else None


def test_draw_move_send_up_win_and_the_record(tmp_path):
    from navkit import commands
    from navkit.events import DoubleClickEvent, KeyEvent, MouseClickEvent

    from navigator_plugin_klondike.commands import PlayKlondike
    from navigator_plugin_klondike.game import Game, State

    S, H = 0, 1
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)

        def set_table(a):
            state = State()
            state.tableau = [[(9, S, True)], [(8, H, True)], [(1, H, True)], [], [], [], []]
            state.stock = [(5, S)]
            _window(a).new_game(1, Game(1, state=state))

        def click(x, y, double=False):
            def press(a):
                table = _window(a).table
                event = MouseClickEvent(x=x, y=y, button="left")
                a.shell.spawn(table.on_double_click(DoubleClickEvent.of(event)) if double
                              else table.on_mouse_click(event))
            return press

        def look(name):
            def note(a):
                state = _window(a).game.state
                seen[name] = ([list(c) for c in state.tableau[:3]], list(state.waste), [list(f) for f in state.foundations])
            return note

        def nearly_won(a):
            state = State()
            state.foundations = [[(r, s) for r in range(1, 14)] for s in range(3)] + [[(r, 3) for r in range(1, 13)]]
            state.tableau = [[(13, 3, True)], [], [], [], [], [], []]
            _window(a).new_game(1, Game(1, state=state))
            _window(a).seconds = 95

        def read_record(a):
            box = _box(a, "BestScoresDialog")
            seen["record"] = [[label.text for label in line] for line in box.lines]
            box.close(None)

        def abandon(a):
            w = _window(a)
            w.new_game(3)
            w.game.draw()
            w.close()

        def records(a):
            from navigator_plugin_klondike import records as kept

            seen["records"] = kept()

        run_app(app, [Until(lambda a: a.plugins.get("klondike").state == "started"),
                      lambda a: a.shell.spawn(commands.run(a, PlayKlondike())), Until(lambda a: _window(a) is not None),
                      set_table,
                      # Keys: Space draws; Enter on column 2 picks the 8, Enter on column 1 puts it on the 9.
                      lambda a: a.post_event(KeyEvent("space")), IDLE,
                      lambda a: a.post_event(KeyEvent("2", char="2")), lambda a: a.post_event(KeyEvent("enter")),
                      lambda a: a.post_event(KeyEvent("1", char="1")), lambda a: a.post_event(KeyEvent("enter")),
                      IDLE, look("by_keys"),
                      # The mouse: a double click on the Ace sends it up.
                      click(2 * 8 + 1, 2, double=True), IDLE, look("by_mouse"),
                      nearly_won, lambda a: a.post_event(KeyEvent("f3")), IDLE,
                      lambda a: seen.__setitem__("said", _window(a).said.text),
                      lambda a: a.post_event(KeyEvent("f4")),
                      Until(lambda a: _box(a, "BestScoresDialog") is not None), read_record, IDLE,
                      abandon, IDLE, records])
    tableau, waste, _ = seen["by_keys"]
    assert waste == [(5, S)]
    assert tableau[0] == [(9, S, True), (8, H, True)] and tableau[1] == []
    assert seen["by_mouse"][2][0] == [(1, H)] and seen["by_mouse"][0][2] == []
    assert seen["said"].startswith("Won in 1:35!")
    # Two deals played with draw one: the one moved in and left for the next (played, not won), and the won one.
    assert seen["record"][0] == ["~Draw one~", "~2~", "~1~", "~1:35~", "~1~"]
    assert seen["records"]["draw3"] == {"played": 1, "won": 0, "best": 0, "fewest": 0}


def test_setup_ok_saves_the_settings_section(tmp_path):
    # Setup's OK wrote the section with a save() a Section does not have (AttributeError in the field).
    from navkit.events import KeyEvent

    from navigator.settings import SETTINGS
    from navigator_plugin_klondike.commands import PlayKlondike

    def window(a):
        return next((w for w in a.shell.desktop.windows() if type(w).__name__ == "KlondikeWindow"), None)

    def setup_box(a):
        return a.modal is not None and type(a.modal).__name__.endswith("SetupDialog")

    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)
        run_app(app, [lambda a: a.spawn(a.run_command(PlayKlondike())), Until(lambda a: window(a) is not None),
                      lambda a: a.spawn(window(a).setup()), Until(setup_box), KeyEvent("enter"),
                      Until(lambda a: not setup_box(a) and SETTINGS.path is not None
                            and "[plugin_klondike]" in SETTINGS.path.read_text())], timeout=30)
