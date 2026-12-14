<!-- source: 61af99a2ba22 -->
# VerticalLayout

Potomci jeden pod druhým, shora dolů, každý tak široký jako rozvržení. Rozvržení spočítá výšku každého potomka,
takže jeho potomci neberou `y`, `height` ani `anchors`: každý si o místo řekne pokyny pro styl `basis` a `grow`.
Rozvržení samo nic nevykresluje.

![Sloupec vstupních řádků s popisky a pod ním řada tlačítek](../../en/widgets/shots/vertical-layout.svg)

## Ve značkování

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

Každý potomek má pevný `basis` a `grow: 0` kromě prázdného popisku, který zabere zbytek: zvětšete výšku dialogového
okna a tlačítka zůstanou dole. Rozvržení uvnitř rozvržení je způsob, jak sestavit rámeček z řádků a sloupců.

## V Pythonu

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `spacing` | `0` | Prázdné řádky mezi dvěma viditelnými potomky. |
| `justify` | `"start"` | `start`, `center` nebo `end`: kde potomci stojí, když žádný neroste a sloupec nevyplní. |

Každý potomek nese dva pokyny pro styl, které čte rozvržení:

| Pokyn | Výchozí | Co to je |
|---|---|---|
| `basis` | `0` | Řádky, o které potomek žádá, přidělené nejdříve, v pořadí. |
| `grow` | `1` | Jeho váha při dělení zbytku, když je každý `basis` přidělen; `0` ho drží na jeho `basis`. |

Skrytý potomek nedostane žádné místo ani mezeru, takže jeho skrytím se mezera uzavře. Potomek, na kterého nezbude
žádný řádek, se omezí na nulu, místo aby stlačil ty před sebou.

## Viz také

- [`VerticalLayout` v referenční příručce knihovny](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md#rozvržení)
