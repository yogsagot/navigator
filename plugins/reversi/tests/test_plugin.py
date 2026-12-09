"""The plugin in Navigator: ≡'s entry opens the window, a person moves, the computer answers on a thread, undo
goes back to your move, the end counts in the record."""

from __future__ import annotations

from conftest import PACKAGE

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app


def _window(app):
    return next((w for w in app.shell.desktop.windows() if type(w).__name__ == "ReversiWindow"), None)


def _box(app, name):
    modal = app.modal
    return modal if modal is not None and type(modal).__name__ == name else None


def test_play_the_computer_undo_and_the_record(tmp_path, monkeypatch):
    from navkit import commands
    from navkit.events import KeyEvent

    from navigator_plugin_reversi import ai
    from navigator_plugin_reversi.commands import PlayReversi
    from navigator_plugin_reversi.game import DARK, LIGHT, Game

    real = ai.choose
    monkeypatch.setattr(ai, "choose", lambda board, side, strength, rng=None: real(board, side, "easy"))
    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)
        # Only now: the window's module imported before the plugin joins its markup would be a bare half.
        from navigator_plugin_reversi.reversi_window import reversi_window

        monkeypatch.setattr(reversi_window, "PAUSE", 0)

        def to_19(a):
            _window(a).board.cursor = 19

        def answered(a):
            w = _window(a)
            return w.game.side == DARK and len(w.game.history) == 2 and not w.thinking

        def look(a):
            w = _window(a)
            seen["after"] = (w.game.count(DARK) + w.game.count(LIGHT), w.said.text, w.info.text)

        def undo(a):
            _window(a).undo()
            seen["undone"] = (len(_window(a).game.history), _window(a).game.side)

        def nearly_won(a):
            # One move left, Dark's: it takes the last square and wins.
            w = _window(a)
            game = Game()
            game.board = [DARK] * 62 + [LIGHT, 0]
            w.new_game(LIGHT, "normal", game)

        def read_record(a):
            box = _box(a, "BestScoresDialog")
            seen["record"] = [[label.text for label in line] for line in box.lines]
            box.close(None)

        def again(a):
            from navigator_plugin_reversi import record, records

            record("normal", "draws")  # a second game at a strength adds to its row
            seen["records"] = records()

        run_app(app, [Until(lambda a: a.plugins.get("reversi").state == "started"),
                      lambda a: a.shell.spawn(commands.run(a, PlayReversi())), Until(lambda a: _window(a) is not None),
                      to_19, lambda a: a.post_event(KeyEvent("enter")), Until(answered, timeout=5), look,
                      undo, IDLE, nearly_won, lambda a: _window(a).play_at(63), IDLE,
                      lambda a: seen.__setitem__("end", _window(a).said.text),
                      lambda a: a.post_event(KeyEvent("f4")),
                      Until(lambda a: _box(a, "BestScoresDialog") is not None), read_record, IDLE, again])
    assert seen["after"][0] == 6  # two discs placed, one each
    assert seen["after"][1].startswith("The computer played ") and seen["after"][1].endswith("Your move")
    assert seen["undone"] == (0, DARK)  # back past the computer's move to yours
    assert seen["end"].startswith("You win, 64–0!")
    assert seen["record"][1] == ["~Normal~", "~1~", "~0~", "~0~"]
    assert seen["records"] == {"normal": {"wins": 1, "losses": 0, "draws": 1}}


def test_setup_ok_saves_the_settings_section(tmp_path):
    # Setup's OK wrote the section with a save() a Section does not have (AttributeError in the field).
    from navkit.events import KeyEvent

    from navigator.settings import SETTINGS
    from navigator_plugin_reversi.commands import PlayReversi

    def window(a):
        return next((w for w in a.shell.desktop.windows() if type(w).__name__ == "ReversiWindow"), None)

    def setup_box(a):
        return a.modal is not None and type(a.modal).__name__.endswith("SetupDialog")

    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)
        run_app(app, [lambda a: a.spawn(a.run_command(PlayReversi())), Until(lambda a: window(a) is not None),
                      lambda a: a.spawn(window(a).setup()), Until(setup_box), KeyEvent("enter"),
                      Until(lambda a: not setup_box(a) and SETTINGS.path is not None
                            and "[plugin_reversi]" in SETTINGS.path.read_text())], timeout=30)
