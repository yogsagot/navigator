<!-- source: 61af99a2ba22 -->
# VerticalLayout

Lapset allekkain ylhäältä alas, kukin asettelun levyinen. Asettelu laskee jokaisen lapsen korkeuden, joten sen lapset
eivät ota `y`-, `height`- eikä `anchors`-arvoa: kukin pyytää tilaa tyylivihjeillä `basis` ja `grow`. Asettelu ei
piirrä itse mitään.

![Sarake nimiöityjä syöttörivejä ja niiden alla painikerivi](../../en/widgets/shots/vertical-layout.svg)

## Merkintäkielellä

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

Jokaisella lapsella on kiinteä basis ja `grow: 0` paitsi tyhjällä nimiöllä, joka vie jäljelle jäävän: tee
valintaikkunasta korkeampi, niin painikkeet pysyvät alhaalla. Asettelu asettelun sisällä on tapa rakentaa ruutu
riveistä ja sarakkeista.

## Pythonilla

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

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `spacing` | `0` | Tyhjät rivit kahden näkyvän lapsen välissä. |
| `justify` | `"start"` | `start`, `center` tai `end`: missä lapset ovat, kun mikään niistä ei kasva eivätkä ne täytä saraketta. |

Kullakin lapsella on kaksi tyylivihjettä, jotka asettelu lukee:

| Vihje | Oletus | Mikä se on |
|---|---|---|
| `basis` | `0` | Rivit, joita lapsi pyytää; ne myönnetään ensin, järjestyksessä. |
| `grow` | `1` | Sen paino siinä, mitä jää jäljelle, kun jokainen basis on myönnetty; `0` pitää sen basis-koossaan. |

Piilotettu lapsi ei saa tilaa eikä väliä, joten sen piilottaminen sulkee aukon. Lapsi, jolle ei jää rivejä, rajataan
nollaan sen sijaan, että se puristaisi edeltäjiään.

## Katso myös

- [`VerticalLayout` kirjastoviitteessä](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md#asettelut)
