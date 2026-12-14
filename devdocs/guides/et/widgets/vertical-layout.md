<!-- source: 61af99a2ba22 -->
# VerticalLayout

Lapsed üksteise all, ülevalt alla, igaüks paigutusega sama lai. Paigutus arvutab välja iga lapse kõrguse, nii et
selle lapsed ei võta `y`-it, `height`-i ega `anchors`-it: igaüks küsib ruumi stiilivihjetega `basis` ja `grow`.
Paigutus ise ei joonista midagi.

![Veerg siltidega sisestusridu, mille jalamil on nuppude rida](../../en/widgets/shots/vertical-layout.svg)

## Märgistuses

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

Igal lapsel on fikseeritud põhisuurus ja `grow: 0`, välja arvatud tühi silt, mis võtab ülejäänu: tehke dialoogiaken
kõrgemaks ja nupud jäävad jalamile. Paigutus paigutuse sees on viis, kuidas kast ridadest ja veergudest ehitatakse.

## Pythonis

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

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `spacing` | `0` | Tühjad read kahe nähtava lapse vahel. |
| `justify` | `"start"` | `start`, `center` või `end`: kuhu lapsed asetuvad, kui ükski neist ei kasva ja nad veergu ei täida. |

Iga laps kannab kahte stiilivihjet, mida paigutus loeb:

| Vihje | Vaikimisi | Mis see on |
|---|---|---|
| `basis` | `0` | Read, mida laps küsib; antakse esimesena, järjekorras. |
| `grow` | `1` | Selle kaal selles, mis jääb üle, kui kõik põhisuurused on antud; `0` hoiab selle põhisuuruse juures. |

Peidetud laps ei saa ruumi ega vahet, nii et ühe peitmine sulgeb tühimiku. Laps, millele ridu ei jää, surutakse
nullini, selle asemel et pigistada enne seda olevaid.

## Vaata ka

- [`VerticalLayout` teegi teatmikus](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md#paigutused)
