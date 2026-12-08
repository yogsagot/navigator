<!-- source: 5d5c54aadec6 -->
# Widgets desde Python

Todo o que fai o marcado pódese facer en Python: o marcado só xera Python. Esta páxina constrúe, cambia, vincula,
atopa, enfoca e elimina widgets en código, e remata coas regras que morden.

## Construír

Todo [`Widget`](../../reference/navkit/widget.md#widget) recibe a súa xeometría e `parent` como argumentos con nome. Un
compoñente recibe ademais cada propiedade que declara:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Todo fillo que constrúe o marcado dun compoñente xa está aí despois do construtor: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Engadir e colocar

`parent.add(child)` (ou `parent=` no construtor) engade un widget. Se se engade a un widget que xa está na pantalla,
disponse e móntase de inmediato.

Un pai `Widget` simple dispón os seus fillos no seu propio tamaño a menos que un lado estea **vinculado**. Para
colocar un fillo vostede mesmo, vincúleo:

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

Os fillos dun compoñente de marcado (un `Dialog`, unha `Window`) conservan o que se lles dá: un compoñente nunca
dispón os seus fillos.

## Un widget propio, executado sen pantalla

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

- Todo manexador `on_*` é `async def`; un síncrono rexéitase cando se crea a clase.
- Un manexador devolve True cando consumiu o evento.
- Un atributo reactivo escrito en calquera sitio repinta todo o que o leu.

## Cambiar propiedades

Asigne un atributo reactivo e todo o que o le ségueo. Hai dúas cousas que se rexeitan ou se perden:

- **Asignar sobre unha vinculación viva lanza unha excepción.** Primeiro desvincúlea con `unbind()`.
- **Unha colección debe substituírse, non modificarse**, para que conte como cambiada: `w.items = [*w.items, "new"]`,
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

`unbind()` nomea o atributo pola súa declaración (`Widget.width`, `Label.text`), non por unha cadea.

Unha vinculación **cedente** (yielding) é un valor por defecto que unha asignación simple substitúe en vez de
rexeitala. Os textos traducidos do marcado vincúlanse así, e por iso `dialog.ok.text = "~S~ave"` funciona sobre
`text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

O aspecto dun widget defínese con `inline_style` ou `merge_style()`; o seu `style` é calculado e non se pode asignar.

## Os efectos van en `mounted()`

Un [`effect`](../../reference/navkit/reactive.md#effect) executa unha función agora e de novo cada vez que cambia o
que leu. Eliminar un widget descarta os seus efectos, así que un widget que se pode eliminar e volver poñer (toda
caixa de diálogo, toda xanela) decláraos en [`mounted()`](../../reference/navkit/widget.md#widgetmounted), que se
executa en cada engadido. Libere o que estea fóra do grafo reactivo (un temporizador, un proceso) en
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

Fóra dun bucle en execución, chame a `settle()` de `navigator.testing` entre un cambio e a lectura do que fixo un
efecto.

## Atopar widgets

Non hai linguaxe de consultas; a árbore son atributos simples.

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
| un fillo do marcado | o seu `id` como atributo: `dialog.ok`, `field.entry` |
| a árbore | `widget.children`, `widget.parent` |
| a aplicación | `widget.application` (None ata que se engade) |
| o que ten o teclado | `app.focused` |
| a caixa de diálogo ou o menú de enriba | `app.modal` |
| as xanelas | `desktop.windows()`, `desktop.active_window` |
| os controis dunha caixa de diálogo | `dialog.controls()` |

`Widget.name` é o que coincide cun selector `#name` nunha folla de estilos; non é un id.

## Foco

[`focus()`](../../reference/navkit/widget.md#widgetfocus) dálle o teclado a un widget e responde se puido: debe ter
`can_focus`, ser visible, non estar desactivado, estar engadido e estar dentro da caixa de diálogo de enriba se hai
unha. `app.focus_next()` e `app.focus_next(reverse=True)` son Tab e Shift+Tab.

**Mova o foco na mesma chamada que cambia o que se mostra**, nunca desde un efecto, que só se executa despois de todo
o lote de eventos:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Unha caixa de diálogo ou unha xanela indica que control recibe primeiro o teclado con `first_focus`, en marcado ou
como argumento con nome.

## Eliminar

`parent.remove(child)` desmonta o fillo e todo o que ten debaixo, executa o seu `unmounting()`, descarta os seus
efectos e solta o foco se estaba dentro. O widget pódese engadir de novo máis tarde.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Pechar xanelas e caixas de diálogo

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Nunca elimine a man unha caixa de diálogo ou unha xanela do seu pai: `close()` tamén responde a quen a agarda e activa
a seguinte xanela.

## Iniciar caixas de diálogo desde manexadores

Un manexador que agarda unha caixa de diálogo conxela o programa: retén o bucle que pintaría a caixa de diálogo e lle
entregaría as teclas. Inicie o traballo con `spawn` e retorne:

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

`spawn` precisa unha aplicación en execución; lanza unha excepción nun widget que non estea engadido a unha.
