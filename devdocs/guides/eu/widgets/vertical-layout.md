<!-- source: 61af99a2ba22 -->
# VerticalLayout

Haurrak bata bestearen azpian, goitik behera, bakoitza antolamenduaren zabalera berekoa. Antolamenduak haur bakoitzaren altuera kalkulatzen du, beraz haren haurrek ez dute `y`, `height` edo `anchors` hartzen: bakoitzak `basis` eta `grow` estilo-aholkuekin eskatzen du lekua. Antolamendu batek ez du ezer margotzen berak.

![Etiketadun sarrera-lerroen zutabe bat, oinean botoi-errenkada bat duela](../../en/widgets/shots/vertical-layout.svg)

## Markaketan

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

Haur guztiek basis finkoa eta `grow: 0` dute, etiketa hutsak izan ezik, gelditzen dena hartzen baitu: egin elkarrizketa-koadroa altuagoa, eta botoiak oinean gelditzen dira. Antolamendu baten barruko antolamendua da koadro bat errenkadaz eta zutabez eraikitzeko modua.

## Pythonen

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

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `spacing` | `0` | Ikusgai dauden bi haurren arteko errenkada hutsak. |
| `justify` | `"start"` | `start`, `center` edo `end`: haurrak non kokatzen diren, haietako bat ere handitzen ez denean eta zutabea betetzen ez dutenean. |

Haur bakoitzak bi estilo-aholku ditu, antolamenduak irakurtzen dituenak:

| Aholkua | Lehenetsia | Zer den |
|---|---|---|
| `basis` | `0` | Haurrak eskatzen dituen errenkadak, lehenik ematen direnak, ordenan. |
| `grow` | `1` | Haren pisua basis guztiak eman ondoren gelditzen denean; `0` balioak bere basis-ean mantentzen du. |

Ezkutatutako haur batek ez du ez lekurik ez tarterik jasotzen, beraz bat ezkutatzeak hutsunea ixten du. Errenkadarik gabe gelditzen den haur bat zerora mugatzen da, aurrekoak estutu beharrean.

## Ikusi hauek ere

- [`VerticalLayout` liburutegiaren erreferentzian](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md#antolamenduak)
