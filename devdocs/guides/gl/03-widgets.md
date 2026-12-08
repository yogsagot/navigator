<!-- source: 80b88576cd08 -->
# Widgets

Un [`Widget`](../../reference/navkit/widget.md#widget) é un rectángulo nunha árbore. Pinta as súas propias celas,
pode tomar o teclado e recibe os eventos do rato dirixidos a el. Todo o que hai na pantalla, desde o marco dunha
fila dun panel ata o escritorio enteiro, é un widget.

## Xeometría

`x`, `y`, `width` e `height` son reactivos e **relativos ao pai**. A raíz está na orixe da pantalla.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

A aplicación chama a [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) sobre a raíz en cada
cambio de tamaño. De forma predeterminada un widget ocupa toda a área e pásalla aos seus fillos, respectando
calquera lado que teña unha vinculación. Así que **un widget colocado desde Python vincula os seus lados** en vez de
asignalos, ou a primeira disposición fará que sexa tan grande coma o seu pai:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) e
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) son atallos para [vinculacións](04-reactive.md);
calquera outra forma é un `bind()` propio:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

No marcado, a xeometría escríbese como propiedades e `anchors:`, e toda ela está vinculada.

## Pintado

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) pinta o widget pero non os seus fillos. A
[`Surface`](../../reference/navkit/screen.md#surface) cobre exactamente o widget, así que pinte a partir de `0, 0`;
non se pode chegar a nada de fóra.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) enche un rectángulo.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) pinta unha cadea
  e devolve as celas usadas.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) pinta unha cadea en
  varios estilos, dados como pares `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) debuxa un
  marco.

**Pinte o texto con `draw_text`/`draw_runs`, nunca cela a cela.** Estes dispoñen o hebreo e o árabe, os caracteres
anchos e as marcas combinables, e reflíctense nunha pantalla de dereita a esquerda. Un rótulo cunha letra resaltada
é unha soa chamada a `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

As cores veñen da folla de estilos: `self.style` para o widget, `self.part_style("row", selected=True)` para unha
parte con nome que el pinta (vexa [Follas de estilos](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) pinta por riba dos fillos, para a decoración
que debe quedar enriba.

## A árbore

[`add(child)`](../../reference/navkit/widget.md#widgetadd) engade o fillo ao final e devólveo; o último fillo está
enriba. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) sepárao a el e a todo o que ten debaixo.
`parent` e `children` son o que din.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Tamén se lle pode dar a un fillo o seu pai no construtor: `Label(parent=dialog)`.

## Ciclo de vida: `mounted()` e `unmounting()`

Un widget está *montado* mentres está na árbore dunha aplicación
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) chámase unha vez que se une (primeiro os pais);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) xusto antes de que saia (primeiro os fillos).
Ambos son métodos síncronos simples.

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

Os efectos créanse tamén en `mounted()`; `remove()` elimínaos (vexa [Valores reactivos](04-reactive.md)).

## Foco

As teclas van a [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Un widget que as
queira pon `can_focus = True` e toma o teclado con [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) avanza pola orde de tabulación (os widgets
visibles e que poden ter o foco, na orde da árbore).

Unha tecla vai primeiro ao widget co foco e despois a cada un dos seus antecesores, ata que un manexador devolve
`True`. Sen nada co foco só chega á raíz.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Poña `can_focus` en `__init__` ou co marcado, nunca como un atributo de clase simple: iso ocultaría o reactivo.

## Teclas e rato

`on_key` recibe un [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` é a tecla completa
(`"ctrl+shift+f6"`), `matches()` compara con especificacións, `char` é o texto tecleado, `is_printable` di se hai que
inserilo.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` recibe un [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) nas **coordenadas
propias do widget**. Recibe todos os informes do rato, movementos e roda incluídos, así que comprobe `action` e
`button`. Un dobre clic chega como `DoubleClickEvent` (`on_double_click`) despois da súa pulsación; un pegado como
`PasteEvent` (`on_paste`), ofrecido ao camiño do foco igual ca unha tecla.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

As teclas vinculadas a ordes son mellor ferramenta ca un `on_key` longo; vexa
[Eventos, ordes e teclas](05-events-commands-keys.md).

## Widgets modais e superposicións

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) engade un widget como último fillo
da raíz, por riba de todo. Un widget con `modal = True` toma toda a entrada mentres está montado: o foco queda
dentro del, os clics de fóra non chegan a nada e a táboa de teclas da propia aplicación faise a un lado. Ao
eliminalo devólvese o foco.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

As caixas de diálogo, as xanelas e os menús constrúense sobre isto; o `Dialog.execute()` de navml superponse a si
mesmo e responde cando se pecha ([Caixas de diálogo e controis](09-dialogs-and-controls.md)). A xeometría dunha caixa
de diálogo debe estar vinculada pola mesma razón ca a da xanela emerxente de aquí.

## O cursor

O cursor do terminal só se mostra onde o pide un widget do camiño do foco.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) devolve `(x, y)` nas coordenadas
propias do widget, ou `None`. A súa forma é a propiedade de estilo
[`caret`](../../reference/navkit/widget.md#widgetcaret).

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
