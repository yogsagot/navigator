<!-- source: c7cb46934b2d -->
# Widget

Die Basisklasse von navkit, die alles auf dem Bildschirm ist: ein Rechteck in seinem Elternwidget, mit Kindern,
einem Style aus dem Stylesheet und einem `render`, das es zeichnet. Ein eigenes Widget ist eine Unterklasse, die
ihren Zustand als `reactive`-Felder deklariert und diese zeichnet; alles, was eines davon ändert, zeichnet es neu.

![Drei Füllstandsanzeigen, von einem eigenen Widget gezeichnet: CPU, Memory und Disk](../../en/widgets/shots/widget.svg)

## In Markup

Ein Dokument, dessen Wurzel keine Basis hat, `Name:`, leitet sich von `Widget` ab. Markup baut ein Widget aus
anderen zusammen; eines, das sich selbst zeichnet, tut das im `render` seiner handgeschriebenen Hälfte.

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

## In Python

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

Eine einfache `Widget`-Unterklasse nimmt nur die Schlüsselwortargumente der Basis (Geometrie, `parent`,
`inline_style`): Ihre eigenen reaktiven Felder werden nach dem Erzeugen zugewiesen. Eine Markup-Komponente und ein
[Control](control.md) nehmen ihre auch als Schlüsselwortargumente. Ein einfaches `Widget` legt seine Kinder auf die
eigene Größe aus, sofern keine Seite gebunden ist: `pin_rect` bindet alle vier.

Ein Stylesheet gestaltet die neue Klasse über ihren Namen und ihre Teile nach `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Text wird mit `draw_text` oder `draw_runs` gezeichnet, nie Zelle für Zelle, damit Hebräisch und Arabisch in der
richtigen Reihenfolge erscheinen.

## Was eine Unterklasse verwendet

| Name | Bedeutung |
|---|---|
| `x`, `y`, `width`, `height` | Seine Lage im Elternwidget. Binden Sie sie (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), um sie zu halten. |
| `visible` | Ob es und seine Kinder gezeichnet und erreicht werden. |
| `can_focus` | Ob es die Tastatur nimmt; `focus()` gibt sie ihm. |
| `tooltip` | Was die auf ihm ruhende Maus zeigt; `tooltip_at(x, y)` für ein Widget, das mehrere Dinge zeichnet. |
| `inline_style`, `merge_style()` | Seine eigenen Deklarationen, über denen des Stylesheets. `style` wird aus beiden berechnet. |
| `parts`, `part_style(name, **states)` | Die Stücke, die es in eigenem Aussehen zeichnet, und wie jedes in einem Zustand aussieht. |
| `default_height` | Seine Höhe, wenn keine angegeben ist. |
| `render(surface)` | Zeichnet es, in seinen eigenen Koordinaten. |
| `mounted()`, `unmounting()` | Wenn es in einen lebenden Baum eingehängt wird und ihn verlässt: Effekte und Timer starten und enden hier. |
| `on_key`, `on_mouse_click`, `on_<event>` | Handler, alle `async`; `True` heißt behandelt. |
| `keys` | Eine Tastentabelle, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Seine Kinder. |
| `emit(event)` | Löst ein Ereignis bei ihm und seinen Vorfahren aus. |

## Siehe auch

- [`Widget` in der Bibliotheksreferenz](../../../reference/navkit/widget.md#widget)
- [Control](control.md), die Basis von allem, was ein Dialog fokussieren kann
- [Widgets aus Python](../11-widgets-from-python.md) und [Stylesheets](../06-stylesheets.md)
