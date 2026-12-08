"""The plugin in Navigator: ≡'s entry opens the window, keys and clicks play, a win asks a name and keeps the
time, a loss says so."""

from __future__ import annotations

import random

from conftest import PACKAGE

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app


def _window(app):
    return next((w for w in app.shell.desktop.windows() if type(w).__name__ == "MinesWindow"), None)


def _box(app, name):
    modal = app.modal
    return modal if modal is not None and type(modal).__name__ == name else None


def test_win_by_keys_and_clicks_then_lose(tmp_path):
    from navkit import commands
    from navkit.events import KeyEvent, MouseClickEvent

    from navigator_plugin_mines.commands import PlayMines
    from navigator_plugin_mines.game import Minefield, Size

    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)

        def small(a):
            game = Minefield(Size(5, 5, 1), random.Random(0))
            game.mines, game.started = {(0, 0)}, True
            _window(a).new_game(game=game)
            _window(a).seconds = 42

        def right_click_mine(a):
            board = _window(a).board
            a.shell.spawn(board.on_mouse_click(MouseClickEvent(x=1 + 0 * 2, y=1 + 0, button="right")))

        def cursor_far(a):
            _window(a).board.cursor = (4, 4)  # the click put it on the flag

        def look(a):
            w = _window(a)
            seen["info"], seen["title"] = w.info.text, w.title

        def name_it(a):
            box = _box(a, "WinnerDialog")
            box.player.value = "Ann"
            box.close(box.accept())

        def read_scores(a):
            box = _box(a, "BestScoresDialog")
            seen["lines"] = [[label.text for label in line] for line in box.lines]
            seen["scores_title"] = box.title
            box.close(None)

        def lose(a):
            game = Minefield(Size(5, 5, 1), random.Random(0))
            game.mines, game.started = {(2, 2)}, True
            _window(a).new_game(game=game)
            board = _window(a).board
            a.shell.spawn(board.on_mouse_click(MouseClickEvent(x=1 + 2 * 2, y=1 + 2, button="left")))

        def after_loss(a):
            seen["lost"] = (_window(a).game.lost, _window(a).board.message)

        run_app(app, [Until(lambda a: a.plugins.get("mines").state == "started"),
                      lambda a: a.shell.spawn(commands.run(a, PlayMines())), Until(lambda a: _window(a) is not None),
                      small, right_click_mine, IDLE, look,
                      cursor_far, lambda a: a.post_event(KeyEvent("space")),
                      Until(lambda a: _box(a, "WinnerDialog") is not None), name_it,
                      Until(lambda a: _box(a, "BestScoresDialog") is not None), read_scores, IDLE,
                      lose, IDLE, after_loss])
    assert seen["info"].startswith("Mines left 0")
    assert seen["title"] == "Mines: 5×5, 1 mine"
    assert seen["scores_title"] == "Best Times: 5×5, 1 mine"
    assert seen["lines"][0] == ["~Ann~", "~0:42~"]
    assert seen["lost"] == (True, "Boom!  F2 plays again")
