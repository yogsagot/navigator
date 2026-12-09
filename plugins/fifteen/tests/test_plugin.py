"""The plugin in Navigator: ≡'s entry opens the window, the arrows slide, the solved board asks a name and
keeps the score."""

from __future__ import annotations

from conftest import PACKAGE

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app


def _window(app):
    return next((w for w in app.shell.desktop.windows() if type(w).__name__ == "FifteenWindow"), None)


def _box(app, name):
    modal = app.modal
    return modal if modal is not None and type(modal).__name__ == name else None


def test_solve_by_keys_and_by_click_and_the_best_score(tmp_path):
    from navkit import commands
    from navkit.events import KeyEvent

    from navigator_plugin_fifteen.commands import PlayFifteen
    from navigator_plugin_fifteen.puzzle import Puzzle

    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)

        def nearly(a):
            # Two moves from solved: Left slides 8 into the gap, then a click on the gap's neighbour.
            _window(a).new_game(3, Puzzle(3, tiles=[1, 2, 3, 4, 5, 6, 7, 0, 8]))
            _window(a).puzzle.tiles = [1, 2, 3, 4, 5, 6, 0, 7, 8]

        def click_last(a):
            from navkit.events import MouseClickEvent

            board = _window(a).board
            a.shell.spawn(board.on_mouse_click(MouseClickEvent(x=2 * 6 + 1, y=2 * 3 + 1, button="left")))

        def look(a):
            seen["info"] = _window(a).info.text

        def name_it(a):
            box = _box(a, "WinnerDialog")
            box.player.value = "Ann"
            box.close(box.accept())

        def read_scores(a):
            box = _box(a, "BestScoresDialog")
            seen["title"] = box.title
            seen["lines"] = [[label.text for label in line] for line in box.lines]
            box.close(None)

        run_app(app, [Until(lambda a: a.plugins.get("fifteen").state == "started"),
                      lambda a: a.shell.spawn(commands.run(a, PlayFifteen())), Until(lambda a: _window(a) is not None),
                      nearly, IDLE, lambda a: a.post_event(KeyEvent("left")), IDLE, look,
                      click_last, Until(lambda a: _box(a, "WinnerDialog") is not None), name_it,
                      Until(lambda a: _box(a, "BestScoresDialog") is not None), read_scores, IDLE])
    assert seen["info"].startswith("1 move")
    assert seen["title"] == "Best Scores 3×3"
    assert seen["lines"][0][0] == "~Ann~" and seen["lines"][0][1] == "~2~"


def test_setup_ok_saves_the_settings_section(tmp_path):
    # Setup's OK wrote the section with a save() a Section does not have (AttributeError in the field).
    from navkit.events import KeyEvent

    from navigator.settings import SETTINGS
    from navigator_plugin_fifteen.commands import PlayFifteen

    def window(a):
        return next((w for w in a.shell.desktop.windows() if type(w).__name__ == "FifteenWindow"), None)

    def setup_box(a):
        return a.modal is not None and type(a.modal).__name__.endswith("SetupDialog")

    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)
        run_app(app, [lambda a: a.spawn(a.run_command(PlayFifteen())), Until(lambda a: window(a) is not None),
                      lambda a: a.spawn(window(a).setup()), Until(setup_box), KeyEvent("enter"),
                      Until(lambda a: not setup_box(a) and SETTINGS.path is not None
                            and "[plugin_fifteen]" in SETTINGS.path.read_text())], timeout=30)
