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


def test_a_right_click_on_a_square_flags_it_and_opens_no_menu(tmp_path):
    from navkit.events import MouseClickEvent

    from navigator_plugin_mines.commands import PlayMines
    from navigator_plugin_mines.game import FLAGGED, Minefield, Size
    from navml.widgets.menu.popup_menu import PopupMenu

    def menu(a):
        return next((child for child in a.root.children if isinstance(child, PopupMenu)), None)

    def on_screen(widget, x, y):
        while widget is not None:
            x, y, widget = x + widget.x, y + widget.y, widget.parent
        return x, y

    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)

        def small(a):
            game = Minefield(Size(5, 5, 1), random.Random(0))
            game.mines, game.started = {(0, 0)}, True
            _window(a).new_game(game=game)

        def right_press_on_a_square(a):
            x, y = on_screen(_window(a).board, 1 + 2 * 2, 1 + 1)  # the square at row 1, column 2
            a.post_event(MouseClickEvent(x=x, y=y, button="right", action="press"))

        def look(a):
            seen["state"] = _window(a).board.game.state.get((1, 2))
            seen["menu"] = menu(a)

        def right_press_beside_the_field(a):
            board = _window(a).board
            x, y = on_screen(board, board.width - 1, board.height - 1)  # inside the board, off the squares
            a.post_event(MouseClickEvent(x=x, y=y, button="right", action="press"))

        run_app(app, [lambda a: a.spawn(a.run_command(PlayMines())), Until(lambda a: _window(a) is not None), small,
                      right_press_on_a_square, Until(lambda a: _window(a).board.game.state.get((1, 2)) == FLAGGED),
                      look, right_press_beside_the_field, Until(lambda a: menu(a) is not None),
                      lambda a: menu(a).close(None)])
    assert seen["state"] == FLAGGED and seen["menu"] is None


def test_setup_ok_saves_the_settings_section(tmp_path):
    # Setup's OK wrote the section with a save() a Section does not have (AttributeError in the field).
    from navkit.events import KeyEvent

    from navigator.settings import SETTINGS
    from navigator_plugin_mines.commands import PlayMines

    def window(a):
        return next((w for w in a.shell.desktop.windows() if type(w).__name__ == "MinesWindow"), None)

    def setup_box(a):
        return a.modal is not None and type(a.modal).__name__.endswith("SetupDialog")

    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)
        run_app(app, [lambda a: a.spawn(a.run_command(PlayMines())), Until(lambda a: window(a) is not None),
                      lambda a: a.spawn(window(a).setup()), Until(setup_box), KeyEvent("enter"),
                      Until(lambda a: not setup_box(a) and SETTINGS.path is not None
                            and "[plugin_mines]" in SETTINGS.path.read_text())], timeout=30)
