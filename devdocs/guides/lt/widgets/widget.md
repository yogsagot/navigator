<!-- source: c7cb46934b2d -->
# Widget

navkit bazinė klasė, kuri yra viskas, kas yra ekrane: stačiakampis tėviniame valdiklyje, su vaikais, stiliumi iš
stilių lapo ir metodu `render`, kuris jį piešia. Jūsų paties valdiklis yra poklasis, kuris savo būseną aprašo kaip
`reactive` laukus ir juos piešia; bet kas, kas vieną jų pakeičia, jį perpiešia.

![Trys lygio matuokliai, nupiešti savo paties valdikliu: CPU, Memory ir Disk](../../en/widgets/shots/widget.svg)

## Žymėjime

Dokumentas, kurio šakninis elementas neturi bazės, `Name:`, yra kildinamas iš `Widget`. Žymėjimas sudeda valdiklį iš
kitų; valdiklis, kuris piešia save pats, tai daro savo ranka rašytos pusės `render`.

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

## Python kalba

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

Paprastas `Widget` poklasis priima tik bazinės klasės raktinius argumentus (geometriją, `parent`, `inline_style`):
jo paties reaktyvieji laukai priskiriami jį sukūrus. Žymėjimo komponentas ir [Control](control.md) savuosius priima
taip pat kaip raktinius argumentus. Paprastas `Widget` išdėsto savo vaikus pagal savo dydį, nebent kuri nors kraštinė
susieta: `pin_rect` susieja visas keturias.

Stilių lapas naująją klasę stilizuoja pagal jos pavadinimą, o jos dalis – po `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Tekstas piešiamas su `draw_text` arba `draw_runs`, niekada ne po langelį, kad hebrajų ir arabų kalbos būtų rodomos
teisinga tvarka.

## Ką naudoja poklasis

| Pavadinimas | Kas tai yra |
|---|---|
| `x`, `y`, `width`, `height` | Jo vieta tėviniame valdiklyje. Susiekite jas (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), kad jos išliktų. |
| `visible` | Ar jis ir jo vaikai piešiami ir pasiekiami. |
| `can_focus` | Ar jis gauna klaviatūrą; `focus()` ją atiduoda. |
| `tooltip` | Ką rodo ant jo pastovinti pelė; `tooltip_at(x, y)` valdikliui, kuris piešia kelis dalykus. |
| `inline_style`, `merge_style()` | Jo paties deklaracijos, viršesnės už stilių lapo. `style` apskaičiuojamas iš abiejų. |
| `parts`, `part_style(name, **states)` | Dalys, kurias jis piešia savita išvaizda, ir kaip kiekviena atrodo tam tikroje būsenoje. |
| `default_height` | Jo aukštis, kai jis nenurodytas. |
| `render(surface)` | Jį piešia, jo paties koordinatėmis. |
| `mounted()`, `unmounting()` | Kai jis prisijungia prie gyvo medžio ir jį palieka: čia paleidžiami ir sustabdomi efektai ir laikmačiai. |
| `on_key`, `on_mouse_click`, `on_<event>` | Apdorojimo funkcijos, visos `async`; `True` reiškia „apdorota“. |
| `keys` | Klavišų lentelė, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Jo vaikai. |
| `emit(event)` | Siunčia įvykį jam ir jo protėviams. |

## Taip pat žr.

- [`Widget` bibliotekos žinyne](../../../reference/navkit/widget.md#widget)
- [Control](control.md), visko, ką dialogo langas gali fokusuoti, bazė
- [Valdikliai iš Python](../11-widgets-from-python.md) ir [Stilių lapai](../06-stylesheets.md)
