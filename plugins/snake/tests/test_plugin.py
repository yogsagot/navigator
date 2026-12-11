"""The plugin in Navigator: ≡'s entry opens the window, the arrows start and steer, Space pauses, leaving the
window pauses, the end asks a name and keeps the score."""

from __future__ import annotations

from conftest import PACKAGE

from navigator.testing import IDLE, Sandbox, Until, plugin_app, run_app


def _window(app):
    return next((w for w in app.shell.desktop.windows() if type(w).__name__ == "SnakeWindow"), None)


def _box(app, name):
    modal = app.modal
    return modal if modal is not None and type(modal).__name__ == name else None


def test_play_pause_and_the_best_score(tmp_path):
    from navkit import commands
    from navkit.events import KeyEvent

    from navigator_plugin_snake.commands import PlaySnake

    seen: dict = {}
    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)

        def look(key):
            def note(a):
                g = _window(a).game
                seen[key] = (g.started, g.paused, g.over, _window(a).field.message())
            return note

        def leave(a):
            a.shell.desktop.activate(a.shell.active_manager)  # another window takes the keyboard

        def come_back(a):
            a.shell.desktop.activate(_window(a))

        def crash(a):
            from navigator_plugin_snake.game import STEPS

            g = _window(a).game
            g.turns.clear()
            row, col = g.snake[0]
            step = STEPS[g.direction]
            g.food = (row + step[0], col + step[1])  # one to eat, straight ahead: a score to keep
            # The next piece off the snake's line to the wall: by chance on it, a second bite scored 20.
            g.rng.choice = lambda free: next(cell for cell in free if cell[0] != row and cell[1] != col)
            g.step()
            while not g.over:
                g.step()
            _window(a).tick()  # the window sees the end

        def name_it(a):
            box = _box(a, "WinnerDialog")
            box.player.value = "Ann"
            box.close(box.accept())

        def read_scores(a):
            box = _box(a, "BestScoresDialog")
            seen["lines"] = [[label.text for label in line] for line in box.lines]
            box.close(None)

        run_app(app, [Until(lambda a: a.plugins.get("snake").state == "started"),
                      lambda a: a.shell.spawn(commands.run(a, PlaySnake())), Until(lambda a: _window(a) is not None),
                      look("before"), lambda a: a.post_event(KeyEvent("right")), IDLE, look("started"),
                      lambda a: a.post_event(KeyEvent("space")), IDLE, look("paused"),
                      lambda a: a.post_event(KeyEvent("up")), IDLE, look("again"),
                      leave, IDLE, look("left"), come_back, IDLE,
                      crash, Until(lambda a: _box(a, "WinnerDialog") is not None), name_it,
                      Until(lambda a: _box(a, "BestScoresDialog") is not None), read_scores, IDLE])
    assert seen["before"] == (False, False, False, "An arrow key starts")
    assert seen["started"][:3] == (True, False, False)
    assert seen["paused"][1] and seen["paused"][3].startswith("Paused")
    assert not seen["again"][1]
    assert seen["left"][1]  # the keyboard went to the file manager: paused
    assert seen["lines"][0][:2] == ["~Ann~", "~10~"]  # speed 5, walls: 10 a bite


def test_setup_ok_saves_the_settings_section(tmp_path):
    # Setup's OK wrote the section with a save() a Section does not have (AttributeError in the field).
    from navkit.events import KeyEvent

    from navigator.settings import SETTINGS
    from navigator_plugin_snake.commands import PlaySnake

    def window(a):
        return next((w for w in a.shell.desktop.windows() if type(w).__name__ == "SnakeWindow"), None)

    def setup_box(a):
        return a.modal is not None and type(a.modal).__name__.endswith("SetupDialog")

    with Sandbox(tmp_path / "sandbox"):
        app = plugin_app(PACKAGE, size=(100, 40), directory=tmp_path)
        run_app(app, [lambda a: a.spawn(a.run_command(PlaySnake())), Until(lambda a: window(a) is not None),
                      lambda a: a.spawn(window(a).setup()), Until(setup_box), KeyEvent("enter"),
                      Until(lambda a: not setup_box(a) and SETTINGS.path is not None
                            and "[plugin_snake]" in SETTINGS.path.read_text())], timeout=30)
