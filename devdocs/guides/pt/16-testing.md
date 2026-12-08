<!-- source: f02053352a6d -->
# Testes

Os testes do Navigator rodam a aplicação de verdade sem tela (headless): um terminal falso registra o que seria
desenhado, e os eventos são postados no loop em vez de digitados. Tudo aqui está em
[`navigator.testing`](../../reference/navigator/testing.md), que `tests/conftest.py` reexporta e os plugins importam
diretamente.

## Executando os testes

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` sai com 0 qualquer que seja o resultado: leia a linha de resumo.

## Um Navigator sem tela

Crie o `Navigator` com um [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) e entregue-o a
[`run_app()`](../../reference/navigator/testing.md#run_app) com uma lista de ações. `run_app` inicia o loop, aplica
as ações em ordem, depois encerra a aplicação e retorna.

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

Dentro da suíte do próprio Navigator, as fixtures autouse de `tests/conftest.py` já fazem o que `Sandbox` faz (um banco
de dados `:memory:` vazio, configurações padrão, diretórios XDG dentro de `tmp_path`, nenhum assinante de hooks),
então um teste ali só cria a aplicação:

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

## Ações

Cada ação é uma destas:

| Ação | O que `run_app` faz |
|---|---|
| um `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | posta-o e espera até que seja tratado e desenhado |
| um callable que recebe a aplicação | chama-o no loop e espera da mesma forma |
| um [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | espera até que `predicate(app)` seja verdadeiro; faz o teste falhar depois do timeout |

As teclas têm os nomes das tabelas de teclas: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Um caractere digitado precisa do seu texto: `KeyEvent("n", "n")`.

Os eventos postados a partir de um mesmo callable caem num único lote, e é assim que se testa "um quadro por lote".
Uma exceção numa ação faz o teste falhar com essa exceção. `run_app` retorna o que foi passado a `app.exit(result)`.

## Esperando por trabalho numa thread

`run_app` espera pelos eventos postados, não pelo trabalho que um evento apenas iniciou: a leitura de um arquivo, uma
cópia, um diálogo que um tratador iniciou com spawn. Espere pelo resultado com `Until`, nunca com um número
adivinhado de passos vazios.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): toda tarefa que `spawn` iniciou terminou. Não serve para um
  diálogo deixado aberto, que nunca termina sozinho.
- [`LISTED`](../../reference/navigator/testing.md#listed): a listagem de cada painel chegou. Use-o depois de mover um
  painel, reordená-lo ou preenchê-lo com uma busca.
- `app.modal` é o diálogo do topo, ou None.

## Conduzindo o loop você mesmo

Para uma conversa mais longa com a aplicação, execute `run_async()` na sua própria corrotina e espere com
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) e
[`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` espera até que todo evento postado seja tratado e desenhado: é o que esperar quando uma tecla
não deve mudar nada visível.

## Testando um widget ou um modelo diretamente

Sem um loop rodando, nada esvazia a fila de efeitos reativos. Um teste que altera diretamente o modelo de um widget
chama [`settle()`](../../reference/navigator/testing.md#settle) entre agir e verificar, como o loop faria entre os
lotes:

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

Os efeitos de um widget começam em `mounted()`, então ele precisa estar primeiro numa árvore viva: faça dele a raiz de
uma `Application` num terminal falso.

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

Os testes que passam por `run_app` nunca precisam de `settle()`. Para chamar diretamente um tratador assíncrono,
`awaited(coro)` o executa até o fim.

## Quadros ou renderizações

`FakeTerminal.frames` recebe uma entrada por flush que escreveu algo; `FakeTerminal.painted` é todas elas juntas. A
contagem de renderizações do próprio widget é o número de passadas de desenho. Uma passada que não muda nenhuma
célula não escreve nada, então as duas diferem: verifique aquela que você quer dizer.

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

`FakeTerminal` também registra o que uma aplicação pede a um terminal: `bells`, `clipboard`, `notifications`,
`title`.

## O banco de dados nos testes

Cada teste recebe um banco de dados `:memory:` vazio (a fixture `_fresh_database`; `Sandbox` faz o mesmo). Os modelos
são usados como na aplicação, pela classe:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Nada que um teste grava chega a `~/.local/state/navigator/navigator.db`; só `main()` abre um arquivo.

## Expondo condições de corrida

Duas variáveis de ambiente tornam hostil o tempo das threads, para que um teste que conta com a sorte falhe sempre em
vez de uma vez em cem execuções:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` atrasa tudo o que é enviado a um pool de threads (`asyncio.to_thread`,
  `Background`) e toda thread do navkit, do navml ou do Navigator. Use-a depois de escrever um teste que abre,
  lê, salva ou lista qualquer coisa.
- `NAVIGATOR_SLOW_SCANS=1` acrescenta as varreduras de diretório dos painéis. Um teste que só falha com ela precisa de
  um `LISTED`.

## Num terminal de verdade

O que um terminal falso não consegue mostrar (o modo raw, os códigos de escape realmente enviados, `SIGWINCH`) é
testado executando `python -m navigator` num pty. `tests/test_pty_end_to_end.py` faz isso e é pulado a menos que seja
pedido:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

O padrão: fazer fork num pty, definir seu tamanho, escrever os bytes das teclas, ler o que volta e passar isso ao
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

Dê ao processo filho seu próprio `--database` e `--config`, e um ambiente cujos `HOME` e `XDG_*` apontem para um
diretório temporário, para que ele não toque em nada seu.
