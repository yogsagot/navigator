<!-- source: 80b88576cd08 -->
# Widgets

Un [`Widget`](../../reference/navkit/widget.md#widget) es un rectángulo dentro de un árbol. Pinta sus propias
celdas, puede tomar el teclado y recibe los eventos del ratón dirigidos a él. Todo lo que hay en la pantalla, desde
el marco de una fila de un panel hasta el escritorio entero, es un widget.

## Geometría

`x`, `y`, `width` y `height` son reactivos y **relativos al padre**. La raíz está en el origen de la pantalla.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

La aplicación llama a [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) sobre la raíz en cada
cambio de tamaño. Por defecto, un widget ocupa toda el área y la pasa a sus hijos, respetando cualquier lado que
tenga un enlace. Por eso **un widget colocado desde Python enlaza sus lados** en lugar de asignarlos; si no, la
primera disposición lo hace tan grande como su padre:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) y
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) son atajos para [enlaces](04-reactive.md); cualquier
otra forma es un `bind()` propio:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

En el marcado, la geometría se escribe como propiedades y `anchors:`, y toda ella está enlazada.

## Pintado

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) pinta el widget, pero no a sus hijos. La
[`Surface`](../../reference/navkit/screen.md#surface) cubre exactamente el widget, así que se pinta desde `0, 0`; no
se puede llegar a nada que quede fuera.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) rellena un rectángulo.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) pinta una cadena y
  devuelve las celdas usadas.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) pinta una cadena en varios
  estilos, dados como pares `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) dibuja un marco.

**Pinte el texto con `draw_text`/`draw_runs`, nunca celda a celda.** Estas funciones disponen el hebreo y el árabe,
los caracteres anchos y las marcas combinantes, y reflejan el texto en una pantalla de derecha a izquierda. Un
rótulo con una letra resaltada es una sola llamada a `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Los colores vienen de la hoja de estilos: `self.style` para el widget, `self.part_style("row", selected=True)` para
una parte con nombre que el widget pinta (véase [Hojas de estilos](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) pinta encima de los hijos, para la
decoración que debe quedar por encima.

## El árbol

[`add(child)`](../../reference/navkit/widget.md#widgetadd) añade el hijo al final y lo devuelve; el último hijo está
encima. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) lo separa junto con todo lo que tiene
debajo. `parent` y `children` son lo que su nombre indica.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

A un hijo también se le puede dar su padre en el constructor: `Label(parent=dialog)`.

## Ciclo de vida: `mounted()` y `unmounting()`

Un widget está *montado* mientras forma parte del árbol de una aplicación
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) se llama en cuanto se incorpora (primero los padres);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting), justo antes de que salga (primero los hijos).
Ambos son métodos síncronos normales.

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

Los efectos también se crean en `mounted()`; `remove()` los elimina (véase [Valores reactivos](04-reactive.md)).

## Foco

Las teclas van a [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Un widget que las
quiere pone `can_focus = True` y toma el teclado con [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) avanza por el orden de tabulación (los widgets
visibles que pueden tomar el foco, en el orden del árbol).

Una tecla va primero al widget con el foco y luego a cada uno de sus antecesores, hasta que un manejador devuelve
`True`. Si nada tiene el foco, solo llega a la raíz.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Asigne `can_focus` en `__init__` o desde el marcado, nunca como un atributo de clase normal: ocultaría el reactivo.

## Las teclas y el ratón

`on_key` recibe un [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` es la tecla completa
(`"ctrl+shift+f6"`), `matches()` la compara con especificaciones, `char` es el texto tecleado e `is_printable` indica
si hay que insertarlo.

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

`on_mouse_click` recibe un [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) en **las coordenadas
propias del widget**. Es todo informe del ratón, movimientos y rueda incluidos, así que compruebe `action` y
`button`. Un doble clic llega como `DoubleClickEvent` (`on_double_click`) después de su pulsación; un pegado, como
`PasteEvent` (`on_paste`), que se ofrece a la ruta del foco igual que una tecla.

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

Las teclas asignadas a comandos son mejor herramienta que un `on_key` largo; véase
[Eventos, comandos y teclas](05-events-commands-keys.md).

## Widgets modales y superposiciones

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) añade un widget como último hijo de
la raíz, por encima de todo. Un widget con `modal = True` se queda con toda la entrada mientras está montado: el foco
no sale de él, los clics fuera no llegan a nada y la tabla de teclas propia de la aplicación se aparta. Al quitarlo,
el foco vuelve a donde estaba.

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

Los cuadros de diálogo, las ventanas y los menús se construyen sobre esto; `Dialog.execute()` de navml se superpone
a sí mismo y responde cuando se cierra ([Cuadros de diálogo y controles](09-dialogs-and-controls.md)). La geometría
de un diálogo debe estar enlazada por la misma razón que la del popup de aquí.

## El cursor

El cursor del terminal solo se muestra donde lo pide un widget de la ruta del foco.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) devuelve `(x, y)` en las coordenadas
propias del widget, o `None`. Su forma es la propiedad de estilo [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
