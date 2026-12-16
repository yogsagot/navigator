<!-- source: c5561b764015 -->
# HorizontalLayout

Börn hlið við hlið, frá vinstri til hægri, hvert jafnhátt uppröðuninni. Uppröðunin reiknar út breidd hvers barns,
svo að börn hennar taka hvorki `x`, `width` né `anchors`: hvert biður um rými með stílvísbendingunum `basis` og
`grow`. Uppröðun teiknar ekkert sjálf.

![Leitarröð: merkimiði, innsláttarlína sem tekur afganginn og hnappur](../../en/widgets/shots/horizontal-layout.svg)

## Í ívafi

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Teygðu svargluggann og aðeins innsláttarlínan stækkar. Barn sem segir ekkert hefur `grow: 1` og deilir afganginum
jafnt með systkinum sínum. Stílblaðsregla segir það fyrir heilan klasa í einu: `Dialog Button { basis: 10; grow: 0 }`.

Hvert barn er jafnhátt uppröðuninni. Röðin er ein á hæð, svo að hnappurinn er `flat`, því að skuggi hnapps þarf aðra
röð.

## Í Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Á viðmótshluta sem þegar hefur verið smíðaður bætir `merge_style({"basis": 10, "grow": 0})` vísbendingunum við það
sem hann hefur.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `spacing` | `0` | Auðir reitir milli tveggja sýnilegra barna. |
| `justify` | `"start"` | `start`, `center` eða `end`: hvar börnin sitja þegar ekkert þeirra stækkar og þau fylla ekki röðina. |

Hvert barn ber tvær stílvísbendingar sem uppröðunin les:

| Vísbending | Sjálfgefið | Hvað hún er |
|---|---|---|
| `basis` | `0` | Reitirnir sem barnið biður um, veittir fyrst, í röð. |
| `grow` | `1` | Vægi þess í afganginum þegar hver `basis` hefur verið veittur; `0` heldur því við `basis` sinn. |

Falið barn fær hvorki rými né bil. Að breyta stíl barns eða fela það raðar hinum upp á nýtt.

## Sjá einnig

- [`HorizontalLayout` í uppflettiriti forritasafns](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md#uppraðanir)
