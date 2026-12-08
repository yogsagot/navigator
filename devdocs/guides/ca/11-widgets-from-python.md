<!-- source: 5d5c54aadec6 -->
# Ginys des de Python

Tot el que fa el marcatge es pot fer en Python: el marcatge només genera Python. Aquesta pàgina construeix, canvia,
vincula, troba, dona el focus i treu ginys (widgets) des del codi, i acaba amb les regles que solen fer mal.

## Construir

Cada [`Widget`](../../reference/navkit/widget.md#widget) rep la geometria i el `parent` com a arguments de paraula
clau. Un component també rep cada propietat que declara:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Cada fill que construeix el marcatge d'un component ja hi és després del constructor: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Afegir i col·locar

`parent.add(child)` (o `parent=` al constructor) afegeix un giny. Si s'afegeix a un giny que ja és a la pantalla, es
disposa i es munta de seguida.

Un pare `Widget` simple disposa els seus fills dins de la seva pròpia mida tret que un costat estigui **vinculat**.
Per col·locar un fill vosaltres mateixos, vinculeu-lo:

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

Els fills d'un component de marcatge (un `Dialog`, una `Window`) conserven el que se'ls dona: un component mai no
disposa els seus fills.

## Un giny propi, executat sense pantalla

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

- Cada gestor `on_*` és `async def`; un de síncron es rebutja quan es crea la classe.
- Un gestor retorna True quan ha consumit l'esdeveniment.
- Un atribut reactiu escrit des de qualsevol lloc repinta tot el que l'ha llegit.

## Canviar propietats

Assigneu un atribut reactiu i tot el que el llegeix el segueix. Hi ha dues coses que es rebutgen o es perden:

- **Assignar sobre una vinculació activa llança una excepció.** Primer feu-ne `unbind()`.
- **Una col·lecció s'ha de substituir, no modificar**, perquè compti com a canviada: `w.items = [*w.items, "new"]`,
  mai `w.items.append("new")`.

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

`unbind()` anomena l'atribut per la seva declaració (`Widget.width`, `Label.text`), no per una cadena.

Una vinculació **cedent** (yielding) és un valor per defecte que una assignació simple substitueix en lloc de
rebutjar-la. Els títols traduïts del marcatge es vinculen així, i per això `dialog.ok.text = "~S~ave"` funciona sobre
`text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

L'aspecte d'un giny s'escriu amb `inline_style` o `merge_style()`; el seu `style` és calculat i no es pot assignar.

## Els efectes van a `mounted()`

Un [`effect`](../../reference/navkit/reactive.md#effect) executa una funció ara i de nou cada vegada que canvia el
que ha llegit. Treure un giny n'elimina els efectes, de manera que un giny que es pot treure i tornar a posar (cada
diàleg, cada finestra) els declara a [`mounted()`](../../reference/navkit/widget.md#widgetmounted), que s'executa a
cada connexió a l'arbre. Allibereu tot el que és fora del graf reactiu (un temporitzador, un procés) a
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

Fora d'un bucle en marxa, crideu `settle()` de `navigator.testing` entre un canvi i la lectura del que ha fet un
efecte.

## Trobar ginys

No hi ha cap llenguatge de consultes; l'arbre són atributs simples.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Per arribar a | Feu servir |
|---|---|
| un fill del marcatge | el seu `id` com a atribut: `dialog.ok`, `field.entry` |
| l'arbre | `widget.children`, `widget.parent` |
| l'aplicació | `widget.application` (None fins que s'afegeix a l'arbre) |
| el que té el teclat | `app.focused` |
| el diàleg o menú del damunt | `app.modal` |
| les finestres | `desktop.windows()`, `desktop.active_window` |
| els controls d'un diàleg | `dialog.controls()` |

`Widget.name` és el que coincideix amb un selector `#name` en un full d'estils; no és un id.

## Focus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) dona el teclat a un giny i respon si ho ha pogut fer: ha de
tenir `can_focus`, ser visible, no estar desactivat, estar afegit a l'arbre i ser dins del diàleg del damunt, si n'hi
ha un. `app.focus_next()` i `app.focus_next(reverse=True)` són Tab i Shift+Tab.

**Moveu el focus en la mateixa crida que canvia el que es mostra**, mai des d'un efecte, que només s'executa després
de tot el lot d'esdeveniments:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Un diàleg o una finestra indica quin control rep primer el teclat amb `first_focus`, en el marcatge o com a argument
de paraula clau.

## Treure

`parent.remove(child)` desmunta el fill i tot el que té a sota, executa el seu `unmounting()`, n'elimina els efectes
i treu el focus si era a dins. El giny es pot tornar a afegir més endavant.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Tancar finestres i diàlegs

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

No traieu mai a mà un diàleg ni una finestra del seu pare: `close()` també respon a qui l'espera i activa la finestra
següent.

## Engegar diàlegs des dels gestors

Un gestor que espera un diàleg amb `await` congela el programa: reté el bucle que hauria de pintar el diàleg i
lliurar-li les tecles. Engegueu la feina amb `spawn` i retorneu:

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

`spawn` necessita una aplicació en marxa; llança una excepció en un giny que no hi està connectat.
