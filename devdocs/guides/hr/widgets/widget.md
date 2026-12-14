<!-- source: c7cb46934b2d -->
# Widget

Osnovna klasa navkita, ono što je sve na zaslonu: pravokutnik u roditelju, s djecom, stilom iz stilske tablice i
metodom `render` koja ga iscrtava. Vlastiti widget je podklasa koja svoje stanje deklarira kao polja `reactive` i
iscrtava ih; sve što neko od njih promijeni ponovno ga iscrtava.

![Tri mjerača razine koje crta vlastiti widget: CPU, Memory i Disk](../../en/widgets/shots/widget.svg)

## U označavanju

Dokument čiji korijen nema osnovnu klasu, `Name:`, izvodi se iz `Widget`. Označavanje gradi widget od drugih; onaj
koji sam sebe iscrtava čini to u metodi `render` svoje ručno pisane polovice.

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

## U Pythonu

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

Obična podklasa `Widget` prima samo ključne argumente osnovne klase (geometriju, `parent`, `inline_style`): njezina
se vlastita reaktivna polja dodjeljuju nakon što je izrađena. Komponenta iz označavanja, kao i [Control](control.md),
prima i svoja kao ključne argumente. Obični `Widget` raspoređuje svoju djecu u vlastitu veličinu osim ako je neka
strana vezana: `pin_rect` veže sve četiri.

Stilska tablica stilizira novu klasu po njezinu imenu, a njezine dijelove nakon `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Tekst se iscrtava s `draw_text` ili `draw_runs`, nikad ćeliju po ćeliju, kako bi hebrejski i arapski izašli
pravilnim redom.

## Što podklasa koristi

| Naziv | Što je |
|---|---|
| `x`, `y`, `width`, `height` | Njegovo mjesto u roditelju. Vežite ih (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) da ih zadržite. |
| `visible` | Iscrtavaju li se on i njegova djeca i može li se do njih doći. |
| `can_focus` | Uzima li tipkovnicu; `focus()` mu je daje. |
| `tooltip` | Što prikazuje miš koji miruje na njemu; `tooltip_at(x, y)` za widget koji iscrtava nekoliko stvari. |
| `inline_style`, `merge_style()` | Njegove vlastite deklaracije, iznad onih iz tablice. `style` se izračunava iz obojega. |
| `parts`, `part_style(name, **states)` | Dijelovi koje iscrtava vlastitim izgledom i kako svaki izgleda u nekom stanju. |
| `default_height` | Njegova visina kad nijedna nije zadana. |
| `render(surface)` | Iscrtava ga, u njegovim vlastitim koordinatama. |
| `mounted()`, `unmounting()` | Kad se pridruži živom stablu i kad ga napusti: efekti i tajmeri ovdje počinju i prestaju. |
| `on_key`, `on_mouse_click`, `on_<event>` | Rukovatelji, svi `async`; `True` znači obrađeno. |
| `keys` | Tablica tipki, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Njegova djeca. |
| `emit(event)` | Podiže događaj njemu i njegovim precima. |

## Vidi također

- [`Widget` u referentnom priručniku knjižnice](../../../reference/navkit/widget.md#widget)
- [Control](control.md), osnova svega što dijaloški okvir može fokusirati
- [Widgeti iz Pythona](../11-widgets-from-python.md) i [Stilske tablice](../06-stylesheets.md)
