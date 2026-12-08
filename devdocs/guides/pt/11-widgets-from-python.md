<!-- source: 5d5c54aadec6 -->
# Widgets pelo Python

Tudo o que a marcação faz pode ser feito em Python: a marcação só gera Python. Esta página cria, altera, vincula,
encontra, foca e remove widgets em código, e termina com as regras que costumam causar problemas.

## Construção

Todo [`Widget`](../../reference/navkit/widget.md#widget) recebe a sua geometria e o `parent` como argumentos nomeados.
Um componente também recebe cada propriedade que declara:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Todo filho que a marcação de um componente monta já existe depois do construtor: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Adição e posicionamento

`parent.add(child)` (ou `parent=` no construtor) anexa um widget. Acrescentado a um widget que já está na tela, ele é
posicionado e montado na hora.

Um `Widget` simples como pai distribui os filhos no seu próprio tamanho, a menos que um lado esteja **vinculado**.
Para posicionar um filho você mesmo, vincule-o:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Os filhos de um componente de marcação (um `Dialog`, uma `Window`) mantêm o que recebem: um componente nunca
distribui os seus filhos.

## Um widget seu, executado sem tela

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- Todo tratador `on_*` é `async def`; um síncrono é recusado quando a classe é criada.
- Um tratador devolve True quando consumiu o evento.
- Um atributo reativo escrito em qualquer lugar redesenha tudo o que o leu.

## Alterando propriedades

Atribua um atributo reativo, e tudo o que o lê acompanha. Duas coisas são recusadas ou passam despercebidas:

- **Atribuir sobre um vínculo ativo lança uma exceção.** Primeiro chame `unbind()`.
- **Uma coleção precisa ser substituída, não modificada**, para contar como alterada: `w.items = [*w.items, "new"]`,
  nunca `w.items.append("new")`.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` indica o atributo pela sua declaração (`Widget.width`, `Label.text`), não por uma string.

Um vínculo **cedente** (yielding) é um padrão que uma atribuição simples substitui em vez de recusar. As legendas
traduzidas da marcação são vinculadas assim, e é por isso que `dialog.ok.text = "~S~ave"` funciona sobre
`text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

A aparência de um widget é definida com `inline_style` ou `merge_style()`; o seu `style` é computado e não pode ser
atribuído.

## Efeitos ficam em `mounted()`

Um [`effect`](../../reference/navkit/reactive.md#effect) executa uma função agora e de novo sempre que o que ela leu
muda. Remover um widget descarta os seus efeitos, então um widget que pode ser removido e recolocado (todo diálogo,
toda janela) os declara em [`mounted()`](../../reference/navkit/widget.md#widgetmounted), que roda a cada anexação.
Libere o que estiver fora do grafo reativo (um timer, um processo) em
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Fora de um loop em execução, chame `settle()` de `navigator.testing` entre uma alteração e a leitura do que um efeito
fez.

## Encontrando widgets

Não há linguagem de consulta; a árvore são atributos simples.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Para chegar a | Use |
|---|---|
| um filho da marcação | o seu `id` como atributo: `dialog.ok`, `field.entry` |
| a árvore | `widget.children`, `widget.parent` |
| a aplicação | `widget.application` (None até ser anexado) |
| o que está com o teclado | `app.focused` |
| o diálogo ou menu por cima | `app.modal` |
| as janelas | `desktop.windows()`, `desktop.active_window` |
| os controles de um diálogo | `dialog.controls()` |

`Widget.name` é o que um seletor `#name` numa folha de estilos casa; não é um id.

## Foco

[`focus()`](../../reference/navkit/widget.md#widgetfocus) dá o teclado a um widget e responde se conseguiu: ele precisa
ter `can_focus`, estar visível, não desabilitado, anexado e, se houver um diálogo por cima, dentro dele.
`app.focus_next()` e `app.focus_next(reverse=True)` são Tab e Shift+Tab.

**Mova o foco na mesma chamada que altera o que é mostrado**, nunca a partir de um efeito, que só roda depois do lote
inteiro de eventos:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Um diálogo ou uma janela diz qual controle recebe o teclado primeiro com `first_focus`, na marcação ou como argumento
nomeado.

## Removendo

`parent.remove(child)` desmonta o filho e tudo abaixo dele, executa o `unmounting()` deles, descarta os seus efeitos e
tira o foco, se ele estava lá dentro. O widget pode ser acrescentado de novo mais tarde.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Fechando janelas e diálogos

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Nunca remova um diálogo ou uma janela do seu pai à mão: `close()` também responde a quem o aguarda e ativa a próxima
janela.

## Iniciando diálogos a partir de tratadores

Um tratador que aguarda um diálogo congela o programa: ele segura o loop que desenharia o diálogo e entregaria as
teclas dele. Inicie o trabalho com `spawn` e retorne:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` precisa de uma aplicação em execução; ele lança uma exceção num widget que não está anexado a uma.
