<!-- source: 61af99a2ba22 -->
# VerticalLayout

Vaikai vienas po kitu, iš viršaus į apačią, kiekvienas tokio pat pločio kaip išdėstymas. Išdėstymas pats apskaičiuoja
kiekvieno vaiko aukštį, todėl jo vaikams nenurodomi `y`, `height` ar `anchors`: kiekvienas vietos prašo stiliaus
užuominomis `basis` ir `grow`. Išdėstymas pats nieko nepiešia.

![Įvesties eilučių su užrašais stulpelis ir mygtukų eilutė jo apačioje](../../en/widgets/shots/vertical-layout.svg)

## Žymėjime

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

Kiekvienas vaikas turi fiksuotą `basis` ir `grow: 0`, išskyrus tuščią užrašą, kuris užima tai, kas lieka: padarykite
dialogo langą aukštesnį, ir mygtukai liks apačioje. Išdėstymas išdėstyme – taip langelis sudedamas iš eilučių ir
stulpelių.

## Python kalba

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

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `spacing` | `0` | Tuščios eilutės tarp dviejų matomų vaikų. |
| `justify` | `"start"` | `start`, `center` arba `end`: kur stovi vaikai, kai nė vienas neauga ir jie neužpildo stulpelio. |

Kiekvienas vaikas turi dvi stiliaus užuominas, kurias skaito išdėstymas:

| Užuomina | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `basis` | `0` | Eilutės, kurių vaikas prašo; jos skiriamos pirmiausia, iš eilės. |
| `grow` | `1` | Jo svoris dalijant tai, kas lieka paskyrus visus `basis`; `0` palieka jį ties jo `basis`. |

Paslėptas vaikas negauna nei vietos, nei tarpo, todėl paslėpus vieną tarpas užsiveria. Vaikas, kuriam nebeliko eilučių,
apribojamas iki nulio, o ne spaudžia ankstesniuosius.

## Taip pat žr.

- [`VerticalLayout` bibliotekos žinyne](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md#išdėstymai)
