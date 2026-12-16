<!-- source: c7cb46934b2d -->
# Widget

A clase base de navkit, que é todo o que hai na pantalla: un rectángulo no seu pai, con fillos, un estilo tirado da
folla de estilos e un `render` que o pinta. Un widget propio é unha subclase que declara o seu estado como campos
`reactive` e os pinta; calquera cousa que cambie un deles repíntao.

![Tres medidores de nivel debuxados por un widget propio: CPU, Memory e Disk](../../en/widgets/shots/widget.svg)

## En marcado

Un documento cuxa raíz non ten base, `Name:`, deriva de `Widget`. O marcado constrúe un widget a partir doutros; un
que se pinta a si mesmo faino no `render` da súa metade escrita a man.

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

Unha subclase simple de `Widget` só admite os argumentos por palabra clave da clase base (xeometría, `parent`,
`inline_style`): os seus propios campos reactivos asígnanse despois de creala. Un compoñente de marcado, e un
[Control](control.md), admiten tamén os seus como argumentos por palabra clave. Un `Widget` simple dispón os seus
fillos no seu propio tamaño a menos que un lado estea vinculado: `pin_rect` vincula os catro.

Unha folla de estilos dálle estilo á nova clase polo seu nome, e ás súas partes despois de `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

O texto píntase con `draw_text` ou `draw_runs`, nunca cela a cela, para que o hebreo e o árabe saian en orde.

## O que usa unha subclase

| Nome | Que é |
|---|---|
| `x`, `y`, `width`, `height` | O seu lugar no pai. Vincúleos (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) para conservalos. |
| `visible` | Se el e os seus fillos se pintan e se alcanzan. |
| `can_focus` | Se toma o teclado; `focus()` dállo. |
| `tooltip` | O que mostra o rato parado sobre el; `tooltip_at(x, y)` para un widget que pinta varias cousas. |
| `inline_style`, `merge_style()` | As súas propias declaracións, por riba das da folla. `style` calcúlase a partir de ambas. |
| `parts`, `part_style(name, **states)` | As pezas que pinta cun aspecto propio, e como se ve cada unha nun estado. |
| `default_height` | A súa altura cando non se dá ningunha. |
| `render(surface)` | Píntao, nas súas propias coordenadas. |
| `mounted()`, `unmounting()` | Cando se une a unha árbore viva e cando a deixa: os efectos e os temporizadores comezan e paran aquí. |
| `on_key`, `on_mouse_click`, `on_<event>` | Manexadores, todos `async`; `True` significa atendido. |
| `keys` | Unha táboa de teclas, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Os seus fillos. |
| `emit(event)` | Lanza un evento a el e aos seus antecesores. |

## Vexa tamén

- [`Widget` na referencia da biblioteca](../../../reference/navkit/widget.md#widget)
- [Control](control.md), a base de todo o que unha caixa de diálogo pode enfocar
- [Widgets desde Python](../11-widgets-from-python.md) e [Follas de estilos](../06-stylesheets.md)
