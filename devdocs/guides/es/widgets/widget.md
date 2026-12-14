<!-- source: c7cb46934b2d -->
# Widget

La clase base de navkit, la que es todo lo que hay en la pantalla: un rectángulo dentro de su padre, con hijos, un
estilo de la hoja de estilos y un `render` que lo pinta. Un widget propio es una subclase que declara su estado como
campos `reactive` y los pinta; cualquier cosa que cambie uno lo repinta.

![Tres medidores de nivel dibujados por un widget propio: CPU, Memory y Disk](../../en/widgets/shots/widget.svg)

## En el marcado

Un documento cuya raíz no tiene base, `Name:`, deriva de `Widget`. El marcado construye un widget a partir de otros;
uno que se pinta a sí mismo lo hace en el `render` de su mitad escrita a mano.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## En Python

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

Una subclase simple de `Widget` solo admite las palabras clave de la base (geometría, `parent`, `inline_style`): sus
propios campos reactivos se asignan después de crearla. Un componente de marcado, y un [Control](control.md),
admiten también los suyos como palabras clave. Un `Widget` simple dispone a sus hijos en su propio tamaño salvo que
un lado esté enlazado: `pin_rect` enlaza los cuatro.

Una hoja da estilo a la nueva clase por su nombre, y a sus partes después de `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

El texto se pinta con `draw_text` o `draw_runs`, nunca celda a celda, para que el hebreo y el árabe salgan en orden.

## Lo que usa una subclase

| Nombre | Qué es |
|---|---|
| `x`, `y`, `width`, `height` | Su lugar en el padre. Enlácelos (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) para conservarlos. |
| `visible` | Si él y sus hijos se pintan y se alcanzan. |
| `can_focus` | Si toma el teclado; `focus()` se lo da. |
| `tooltip` | Lo que muestra el ratón detenido sobre él; `tooltip_at(x, y)` para un widget que pinta varias cosas. |
| `inline_style`, `merge_style()` | Sus propias declaraciones, por encima de las de la hoja. `style` se calcula a partir de ambas. |
| `parts`, `part_style(name, **states)` | Las piezas que pinta con aspecto propio, y cómo se ve cada una en un estado. |
| `default_height` | Su alto cuando no se da ninguno. |
| `render(surface)` | Lo pinta, en sus propias coordenadas. |
| `mounted()`, `unmounting()` | Cuándo se une a un árbol vivo y cuándo lo deja: aquí empiezan y terminan los efectos y los temporizadores. |
| `on_key`, `on_mouse_click`, `on_<event>` | Manejadores, todos `async`; `True` significa atendido. |
| `keys` | Una tabla de teclas, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Sus hijos. |
| `emit(event)` | Lanza un evento hacia él y sus ancestros. |

## Véase también

- [`Widget` en la referencia de la biblioteca](../../../reference/navkit/widget.md#widget)
- [Control](control.md), la base de todo lo que un cuadro de diálogo puede enfocar
- [Widgets desde Python](../11-widgets-from-python.md) y [Hojas de estilos](../06-stylesheets.md)
