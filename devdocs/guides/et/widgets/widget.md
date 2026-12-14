<!-- source: c7cb46934b2d -->
# Widget

navkiti baasklass, mis on kõik ekraanil olev: ristkülik oma vanemas, lastega, stiiliga stiililehelt ja meetodiga
`render`, mis selle joonistab. Teie oma vidin on alamklass, mis kirjeldab oma oleku `reactive`-väljadena ja joonistab
need; kõik, mis mõnda neist muudab, joonistab selle uuesti.

![Kolm taseme näidikut, mille joonistab nende oma vidin: CPU, Memory ja Disk](../../en/widgets/shots/widget.svg)

## Märgistuses

Dokument, mille juurel pole baasklassi, `Name:`, tuleneb klassist `Widget`. Märgistus ehitab vidina teistest
vidinatest; vidin, mis joonistab end ise, teeb seda oma käsitsi kirjutatud poole meetodis `render`.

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

## Pythonis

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

Tavaline `Widget`-i alamklass võtab ainult baasklassi võtmesõnaargumente (geomeetria, `parent`, `inline_style`): selle
enda reaktiivsed väljad omistatakse pärast selle loomist. Märgistuskomponent ja [Control](control.md) võtavad ka enda
omad võtmesõnaargumentidena. Tavaline `Widget` paigutab oma lapsed enda suurusesse, kui mõni külg pole seotud:
`pin_rect` seob kõik neli.

Stiilileht stiilib uut klassi selle nime järgi ja selle osi pärast `::`-i:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Tekst joonistatakse meetodiga `draw_text` või `draw_runs`, mitte kunagi lahter korraga, et heebrea ja araabia tekst
tuleksid õiges järjekorras.

## Mida alamklass kasutab

| Nimi | Mis see on |
|---|---|
| `x`, `y`, `width`, `height` | Selle koht vanemas. Siduge need (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), et neid hoida. |
| `visible` | Kas see ja selle lapsed joonistatakse ja on kättesaadavad. |
| `can_focus` | Kas see võtab klaviatuuri; `focus()` annab selle. |
| `tooltip` | Mida näitab hiire peatumine selle kohal; `tooltip_at(x, y)` vidinale, mis joonistab mitut asja. |
| `inline_style`, `merge_style()` | Selle enda deklaratsioonid, stiililehe omade peal. `style` arvutatakse mõlemast. |
| `parts`, `part_style(name, **states)` | Tükid, mida see joonistab omaette välimusega, ja kuidas igaüks olekus välja näeb. |
| `default_height` | Selle kõrgus, kui seda pole antud. |
| `render(surface)` | Joonistab selle, enda koordinaatides. |
| `mounted()`, `unmounting()` | Kui see liitub elava puuga ja lahkub sellest: efektid ja taimerid algavad ja lõpevad siin. |
| `on_key`, `on_mouse_click`, `on_<event>` | Käsitlejad, kõik `async`; `True` tähendab käsitletud. |
| `keys` | Klahvitabel, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Selle lapsed. |
| `emit(event)` | Saadab sündmuse sellele ja selle esivanematele. |

## Vaata ka

- [`Widget` teegi teatmikus](../../../reference/navkit/widget.md#widget)
- [Control](control.md), kõige baas, millele dialoogiaknas saab fookuse anda
- [Vidinad Pythonist](../11-widgets-from-python.md) ja [Stiililehed](../06-stylesheets.md)
