<!-- source: 61af99a2ba22 -->
# VerticalLayout

Potomkovia jeden pod druhým, zhora nadol, každý taký široký ako rozloženie. Rozloženie vypočíta výšku každého
potomka, takže jeho potomkovia nedostávajú `y`, `height` ani `anchors`: každý si o miesto žiada pokynmi pre štýl
`basis` a `grow`. Rozloženie samo nič nevykresľuje.

![Stĺpec vstupných riadkov s menovkami a pod nimi riadok tlačidiel](../../en/widgets/shots/vertical-layout.svg)

## V značkovaní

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

Každý potomok má pevný `basis` a `grow: 0` okrem prázdnej menovky, ktorá zaberie zvyšok: zväčšite výšku dialógového
okna a tlačidlá zostanú dole. Rozloženie vnútri rozloženia je spôsob, ako zostaviť okno z riadkov a stĺpcov.

## V Pythone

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

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `spacing` | `0` | Prázdne riadky medzi dvoma viditeľnými potomkami. |
| `justify` | `"start"` | `start`, `center` alebo `end`: kde potomkovia stoja, keď žiadny z nich nerastie a stĺpec nevyplnia. |

Každý potomok nesie dva pokyny pre štýl, ktoré číta rozloženie:

| Pokyn | Predvolená hodnota | Čo to je |
|---|---|---|
| `basis` | `0` | Riadky, o ktoré potomok žiada, pridelené ako prvé, v poradí. |
| `grow` | `1` | Jeho váha v tom, čo zostane po pridelení všetkých `basis`; `0` ho ponechá na jeho `basis`. |

Skrytý potomok nedostane miesto ani medzeru, takže skrytím sa medzera uzavrie. Potomok, na ktorého nezostanú žiadne
riadky, sa zmenší na nulu namiesto toho, aby stláčal tých pred sebou.

## Pozri tiež

- [`VerticalLayout` v referenčnej príručke knižnice](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md#rozloženia)
