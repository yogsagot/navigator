<!-- source: f02053352a6d -->
# Tests

Les tests de Navigator exécutent la vraie application sans écran (headless) : un faux terminal enregistre ce qui
serait dessiné, et les événements sont postés à la boucle au lieu d'être tapés. Tout ce qui suit se trouve dans
[`navigator.testing`](../../reference/navigator/testing.md), que `tests/conftest.py` réexporte et que les plugins
importent directement.

## Lancer les tests

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` sort avec le code 0 quel que soit le résultat : lisez la ligne de résumé.

## Un Navigator sans écran

Construisez `Navigator` avec un [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) et passez-le à
[`run_app()`](../../reference/navigator/testing.md#run_app) avec une liste d'actions. `run_app` démarre la boucle,
applique les actions dans l'ordre, puis fait quitter l'application et rend la main.

<!-- test -->
```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, Until, run_app

files = Path("listing").resolve()
files.mkdir()
for name in ("a.txt", "b.txt", "c.txt"):
    (files / name).write_text(name)

with Sandbox(Path("home").resolve()):        # settings, database, XDG dirs: all throwaway
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    seen = {}
    run_app(app, [
        Until(lambda a: a.manager.left.items),  # the directory is read
        KeyEvent("end"),
        KeyEvent("insert"),                     # tag it
        lambda a: seen.update(cursor=a.manager.left.selected.name, marked=a.manager.left.marked),
    ])

assert seen == {"cursor": "c.txt", "marked": frozenset({"c.txt"})}
assert not app.is_running and app.terminal.frames
```

Dans la suite de tests de Navigator elle-même, les fixtures autouse de `tests/conftest.py` font déjà ce que fait
`Sandbox` (une base de données `:memory:` vide, les réglages par défaut, les répertoires XDG sous `tmp_path`, aucun
abonné aux hooks), si bien qu'un test n'y fait que construire l'application :

```python
from conftest import LISTED, FakeTerminal, run_app
from navkit.events import KeyEvent
from navigator.__main__ import Navigator


def test_ctrl_h_hides_dot_files(tmp_path):
    (tmp_path / ".hidden").write_text("x")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24))
    seen = []
    run_app(app, [KeyEvent("h", ctrl=True), LISTED,
                  lambda a: seen.extend(entry.name for entry in a.manager.left.items)])
    assert ".hidden" not in seen
```

## Actions

Chaque action est l'une des suivantes :

| Action | Ce que fait `run_app` |
|---|---|
| un `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | le poste, puis attend qu'il soit traité et dessiné |
| un callable qui prend l'application | l'appelle sur la boucle, puis attend de la même façon |
| un [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | attend que `predicate(app)` soit vrai ; fait échouer le test une fois le délai écoulé |

Les touches sont nommées comme dans les tables de touches : `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Un caractère tapé a besoin de son texte : `KeyEvent("n", "n")`.

Les événements postés depuis un même callable arrivent dans un seul lot, et c'est ainsi qu'on teste « une trame par
lot ». Une exception dans une action fait échouer le test avec cette exception. `run_app` renvoie ce qui a été passé à
`app.exit(result)`.

## Attendre un travail dans un thread

`run_app` attend les événements postés, pas le travail qu'un événement n'a fait que lancer : la lecture d'un fichier,
une copie, une boîte de dialogue lancée par un gestionnaire. Attendez le résultat avec `Until`, jamais avec un nombre
d'étapes vides choisi au jugé.

```python
from navigator.testing import IDLE, LISTED, Until

run_app(app, [
    KeyEvent("f7"),
    Until(lambda a: a.modal is not None),          # a box a handler spawned is up
    PasteEvent("reports"),
    KeyEvent("enter"),
    Until(lambda a: (place / "reports").is_dir()), # the result itself
    IDLE,                                          # every spawned task finished (a save, a copy)
    lambda a: a.manager.left.reload(),
    LISTED,                                        # no panel has a directory read in flight
    lambda a: seen.extend(e.name for e in a.manager.left.items),
])
```

- [`IDLE`](../../reference/navigator/testing.md#idle) : chaque tâche lancée par `spawn` est terminée. Pas pour une
  boîte de dialogue restée ouverte, qui ne se termine jamais d'elle-même.
- [`LISTED`](../../reference/navigator/testing.md#listed) : le contenu de chaque panneau est arrivé. À utiliser après
  avoir déplacé un panneau, l'avoir retrié ou l'avoir rempli par une recherche.
- `app.modal` est la boîte de dialogue du dessus, ou None.

## Piloter la boucle soi-même

Pour un échange plus long avec l'application, exécutez `run_async()` dans votre propre coroutine et attendez avec
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) et
[`handled()`](../../reference/navigator/testing.md#handled) :

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.events import KeyEvent, PasteEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, started, wait_until

files = Path("made").resolve()
files.mkdir()


async def main() -> None:
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    task = asyncio.create_task(app.run_async())
    await started(app, app.manager.left)           # running, painted, the panel listed
    try:
        app.post_event(KeyEvent("f7"))             # Make directory
        await wait_until(lambda: app.modal is not None)
        app.post_event(PasteEvent("reports"))
        app.post_event(KeyEvent("enter"))
        await wait_until(lambda: "reports" in [entry.name for entry in app.manager.left.items])
    finally:
        app.exit()
        await task


with Sandbox(Path("home").resolve()):
    asyncio.run(main())

assert (files / "reports").is_dir()
```

`handled(app)` attend que chaque événement posté soit traité et dessiné : c'est ce qu'il faut attendre quand une
touche n'est censée rien changer de visible.

## Tester directement un widget ou un modèle

Sans boucle en marche, rien ne vide la file des effets réactifs. Un test qui modifie directement le modèle d'un widget
appelle [`settle()`](../../reference/navigator/testing.md#settle) entre l'action et la vérification, comme le ferait
la boucle entre deux lots :

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Counter:
    value = reactive(0)


counter = Counter()
seen = []
effect(counter, lambda c: seen.append(c.value))   # runs once now

counter.value = 1
assert seen == [0]                                 # queued, not run yet
settle()
assert seen == [0, 1]
```

Les effets d'un widget démarrent dans `mounted()`, il doit donc d'abord se trouver dans un arbre vivant : faites-en la
racine d'une `Application` sur un faux terminal.

<!-- test -->
```python
from pathlib import Path

from navkit.application import Application
from navigator.lib.appearance.scheme import default_scheme
from navigator.testing import FakeTerminal, Sandbox, settle
from navigator.widgets.manager.panel.panel import Panel

files = Path("panel").resolve()
(files / "sub").mkdir(parents=True)
(files / "a.txt").write_text("a")

with Sandbox(Path("home").resolve()):
    panel = Panel(files, width=40, height=12)
    panel.stylesheet = default_scheme()
    Application(panel, terminal=FakeTerminal(40, 12))   # mounted: its effects run
    settle()
    assert [entry.name for entry in panel.items] == ["..", "sub", "a.txt"]

    panel.cursor = 99
    settle()                                            # the panel clamps it in an effect
    assert panel.selected.name == "a.txt"
```

Les tests qui passent par `run_app` n'ont jamais besoin de `settle()`. Pour appeler directement un gestionnaire
asynchrone, `awaited(coro)` l'exécute jusqu'au bout.

## Trames ou rendus

`FakeTerminal.frames` reçoit une entrée par flush qui a écrit quelque chose ; `FakeTerminal.painted` est leur
concaténation. Le compteur de rendus d'un widget est le nombre de passes de dessin. Une passe qui ne change aucune
cellule n'écrit rien, donc les deux diffèrent : vérifiez celui que vous voulez dire.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Pad(Widget):
    renders = 0

    async def on_key(self, event) -> bool:
        self.invalidate()                 # asks for a repaint that paints the same cells
        return True

    def render(self, surface) -> None:
        self.renders += 1
        surface.fill(0, 0, self.width, self.height, "#", self.style)


def burst(app) -> None:
    for key in "abc":                     # three events, one batch
        app.post_event(KeyEvent(key, key))


terminal = FakeTerminal(20, 5)
pad = Pad()
run_app(Application(pad, terminal=terminal), [KeyEvent("x", "x"), burst])

assert pad.renders == 3                   # the first paint, after "x", after the batch
assert len(terminal.frames) == 1          # only the first changed anything
assert "#" in terminal.painted
```

`FakeTerminal` enregistre aussi ce qu'une application demande à un terminal : `bells`, `clipboard`, `notifications`,
`title`.

## La base de données dans les tests

Chaque test reçoit une base de données `:memory:` vide (la fixture `_fresh_database` ; `Sandbox` fait de même). Les
modèles s'utilisent comme dans l'application, par leur classe :

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Rien de ce qu'écrit un test n'atteint `~/.local/state/navigator/navigator.db` ; seul `main()` ouvre un fichier.

## Débusquer les situations de concurrence

Deux variables d'environnement rendent le calendrier des threads hostile, si bien qu'un test qui compte sur la chance
échoue à chaque fois au lieu d'une fois sur cent :

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` retarde tout ce qui est envoyé à un pool de threads (`asyncio.to_thread`,
  `Background`) et chaque thread de navkit, de navml ou de Navigator. Lancez-le après avoir écrit un test qui ouvre,
  lit, enregistre ou liste quoi que ce soit.
- `NAVIGATOR_SLOW_SCANS=1` y ajoute la lecture des répertoires par les panneaux. Un test qui n'échoue qu'avec lui a
  besoin d'un `LISTED`.

## Sur un vrai terminal

Ce qu'un faux terminal ne peut pas montrer (le mode brut, les séquences d'échappement réellement envoyées,
`SIGWINCH`) se teste en exécutant `python -m navigator` sur un pty. `tests/test_pty_end_to_end.py` le fait et est
ignoré à moins qu'on ne le demande :

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Le principe : forker sur un pty, fixer sa taille, écrire les octets des touches, lire ce qui revient et le donner à
`pyte`.

```python
import fcntl
import os
import pty
import struct
import sys
import termios

pid, fd = pty.fork()
if pid == 0:                                       # the child: the pty is its tty
    os.execvp(sys.executable, [sys.executable, "-m", "navigator", "--database", "/tmp/t.db",
                               "--config", "/tmp/t.ini", "--on-error", "crash"])
fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", 30, 100, 0, 0))  # rows, columns
os.write(fd, b"\x1bx")                             # Alt+X
output = os.read(fd, 65536)                        # what it painted
```

Donnez au processus enfant ses propres `--database` et `--config`, et un environnement dont `HOME` et `XDG_*` pointent
vers un répertoire temporaire, pour qu'il ne touche à rien de ce qui vous appartient.
