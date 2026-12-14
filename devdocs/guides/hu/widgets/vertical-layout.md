<!-- source: 61af99a2ba22 -->
# VerticalLayout

Gyermekek egymás alatt, fentről lefelé, mindegyik olyan széles, mint az elrendezés. Az elrendezés minden gyermek
magasságát maga számítja ki, ezért a gyermekei nem kapnak `y`, `height` vagy `anchors` értéket: mindegyik a `basis`
és a `grow` stílustippel kér helyet. Az elrendezés maga semmit sem rajzol.

![Feliratozott beviteli sorok oszlopa, az alján egy gombsorral](../../en/widgets/shots/vertical-layout.svg)

## A jelölőnyelvben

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

Az üres címke kivételével minden gyermeknek rögzített alapmérete és `grow: 0` értéke van; az üres címke kapja, ami
megmarad: tegye magasabbra a párbeszédablakot, és a gombok az alján maradnak. Elrendezés az elrendezésben: így épül
fel egy doboz sorokból és oszlopokból.

## Pythonban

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

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `spacing` | `0` | Üres sorok két látható gyermek között. |
| `justify` | `"start"` | `start`, `center` vagy `end`: hol állnak a gyermekek, ha egyikük sem nő, és nem töltik ki az oszlopot. |

Minden gyermek két stílustippet hordoz, amelyeket az elrendezés olvas:

| Tipp | Alapérték | Mi ez |
|---|---|---|
| `basis` | `0` | A sorok, amelyeket a gyermek kér; ezeket kapja meg elsőként, sorrendben. |
| `grow` | `1` | A súlya abban, ami minden alapméret kiosztása után megmarad; `0` az alapméretén tartja. |

Egy rejtett gyermek nem kap helyet és térközt sem, így egy elrejtése bezárja a rést. Az a gyermek, amelynek nem
marad sor, nulla sorra szorul, ahelyett hogy az előtte lévőket összenyomná.

## Lásd még

- [`VerticalLayout` a könyvtári referenciában](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md#elrendezések)
