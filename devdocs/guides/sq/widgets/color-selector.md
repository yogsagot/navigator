<!-- source: 54ae5f94b021 -->
# ColorSelector

Një rrjetë katër me katër me gjashtëmbëdhjetë ngjyrat e PC-së, njëra prej tyre e zgjedhur: `TColorSelector` i Turbo Vision. Partneri i tij, `ColorDisplay`, tregon një mostër teksti në ngjyrat që po zgjidhen. *Opsione > Ngjyrat* në Navigator është ndërtuar prej tyre.

![Një përzgjedhës për ngjyrën e përparme dhe një për sfondin, me një mostër teksti në çiftin e zgjedhur](../../en/widgets/shots/color-selector.svg)

## Në shënjim

`color` është një indeks në `COLORS`, gjashtëmbëdhjetë emrat sipas radhës së bajtit të atributit. Një `ColorDisplay` i lidhur me dy përzgjedhës i ndjek ata ndërsa ndryshojnë:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## Në Python

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

Një përzgjedhës është dymbëdhjetë kolona (katër qeliza me nga tre) me katër rreshta. `choose(index)` është ajo që bën një tast ose një klikim; `color` është `-1` kur ajo që mban thirrësi nuk është asnjë nga të gjashtëmbëdhjetat, dhe atëherë asnjë qelizë nuk shënohet.

## Vetitë

| Widget-i | Vetia | Parazgjedhja | Çfarë është |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Indeksi i ngjyrës së zgjedhur në `COLORS`, ose `-1` për asnjë. |
| `ColorDisplay` | `sample` | `Style()` | Stili me të cilin vizatohet mostra. |
| `ColorDisplay` | `text` | `" Text "` | Çfarë tregohet, e përsëritur përgjatë pamjes (e përkthyer). |

Ngjyrat vizatohen sipas emrit, kështu që `blue` është çfarëdo që terminali, ose një paletë e fiksuar, vizaton për blunë. Një `ColorDisplay` nuk e merr kurrë tastierën.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Left, Right | Ngjyra e mëparshme ose e radhës, duke u kthyer në fillim |
| Up, Down | Një rresht lart ose poshtë; jashtë një skaji kalon në kolonën tjetër, kështu që një tast i mbajtur shtypur kalon nëpër çdo ngjyrë |

Një klikim zgjedh qelizën nën treguesin e miut; kur treguesi qëndron mbi njërën, tregohet emri i ngjyrës.

## Shihni edhe

- [`ColorSelector` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Fletët e stilit](../06-stylesheets.md)
