"""The plugin in Navigator: ≡'s entry makes a puzzle on a thread, keys play it, a hint says why, an unfinished
game comes back with the window, a solved one asks a name and keeps the time."""

from __future__ import annotations

import random

from conftest import PACKAGE

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app


def _window(app):
    return next((w for w in app.shell.desktop.windows() if type(w).__name__ == "SudokuWindow"), None)


def _box(app, name):
    modal = app.modal
    return modal if modal is not None and type(modal).__name__ == name else None


def test_play_keep_come_back_and_win(tmp_path):
    from navkit import commands
    from navkit.events import KeyEvent

    from navigator_plugin_sudoku.commands import PlaySudoku
    from navigator_plugin_sudoku.game import Game
    from navigator_plugin_sudoku.puzzle import generate

    seen: dict = {}
    givens, solution = generate("easy", random.Random(9))
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)

        def ready(a):
            w = _window(a)
            return w is not None and w.game is not None

        def known(a):
            w = _window(a)
            w._start(Game(givens, solution, "easy"))
            seen["made"] = True

        def at_first_empty(a):
            w = _window(a)
            w.grid.cursor = next(i for i in range(81) if not givens[i])

        def typed(a):
            w = _window(a)
            seen["typed"] = w.game.values[w.grid.cursor]
            seen["notes"] = w.game.notes

        def note(a):
            w = _window(a)
            seen["noted"] = (w.game.notes[w.grid.cursor], w.said.text, w.info.text)

        def close(a):
            _window(a).close()

        def reopened(a):
            w = _window(a)
            seen["back"] = (w.game.values[w.grid.cursor] if w else None, w.game.givens == givens if w else None)

        def nearly(a):
            w = _window(a)
            w.game.values = list(solution)
            last = next(i for i in range(81) if not givens[i])
            w.game.values[last] = 0
            w.game.hints = 0
            w.game.seconds = 61
            w.grid.cursor = last
            seen["last"] = solution[last]

        def name_it(a):
            box = _box(a, "WinnerDialog")
            box.player.value = "Ann"
            box.close(box.accept())

        def read_scores(a):
            box = _box(a, "BestScoresDialog")
            seen["lines"] = [[label.text for label in line] for line in box.lines]
            box.close(None)

        def hint(a):
            w = _window(a)
            w.game.values = list(givens)
            w.hint()
            seen["hint"] = (w.said.text, w.info.text)

        run_app(app, [Until(lambda a: a.plugins.get("sudoku").state == "started"),
                      lambda a: a.shell.spawn(commands.run(a, PlaySudoku())), Until(ready, timeout=10),
                      known, at_first_empty, lambda a: a.post_event(KeyEvent("5", char="5")), IDLE, typed,
                      lambda a: a.post_event(KeyEvent("5", char="5")), IDLE,
                      lambda a: a.post_event(KeyEvent("insert")), lambda a: a.post_event(KeyEvent("3", char="3")),
                      IDLE, note, close, IDLE,
                      lambda a: a.shell.spawn(commands.run(a, PlaySudoku())), Until(ready), at_first_empty, reopened,
                      nearly,  # a new window: pencil mode starts off
                      lambda a: a.post_event(KeyEvent(str(seen["last"]), char=str(seen["last"]))),
                      Until(lambda a: _box(a, "WinnerDialog") is not None), name_it,
                      Until(lambda a: _box(a, "BestScoresDialog") is not None), read_scores, IDLE,
                      lambda a: a.shell.spawn(_window(a).new_game("easy")), Until(ready), hint])
    assert seen["typed"] == 5
    assert seen["noted"][0] == 1 << 3 and seen["noted"][1] == "Notes: 3" and "Pencil" in seen["noted"][2]
    assert seen["back"] == (0, True)  # the kept game came back, its note-only cell still empty
    assert seen["lines"][0] == ["~Ann~", "~1:01~"]
    assert seen["hint"][0].startswith("Hint: ") and "1 hint" in seen["hint"][1]


def test_setup_ok_saves_the_settings_section(tmp_path):
    # Setup's OK wrote the section with a save() a Section does not have (AttributeError in the field).
    from navkit.events import KeyEvent

    from navigator.settings import SETTINGS
    from navigator_plugin_sudoku.commands import PlaySudoku

    def window(a):
        return next((w for w in a.shell.desktop.windows() if type(w).__name__ == "SudokuWindow"), None)

    def setup_box(a):
        return a.modal is not None and type(a.modal).__name__.endswith("SetupDialog")

    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)
        run_app(app, [lambda a: a.spawn(a.run_command(PlaySudoku())), Until(lambda a: window(a) is not None),
                      lambda a: a.spawn(window(a).setup()), Until(setup_box), KeyEvent("enter"),
                      Until(lambda a: not setup_box(a) and SETTINGS.path is not None
                            and "[plugin_sudoku]" in SETTINGS.path.read_text())], timeout=30)
