<!-- source: 61af99a2ba22 -->
# VerticalLayout

Еншілес виджеттер бірінің астында бірі, жоғарыдан төменге қарай, әрқайсысы орналасудың еніндей. Орналасу әр еншілес виджеттің биіктігін өзі есептейді, сондықтан оның еншілес виджеттері `y`, `height` немесе `anchors` алмайды: әрқайсысы орынды `basis` және `grow` стиль нұсқаулары арқылы сұрайды. Орналасу өзі ештеңе сызбайды.

![Жазулары бар енгізу жолдарының бағаны, оның етегінде батырмалар қатары](../../en/widgets/shots/vertical-layout.svg)

## Белгілеуде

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

Бос жазудан басқа әр еншілес виджеттің тұрақты `basis` мәні және `grow: 0` мәні бар, ал бос жазу қалған орынды алады: диалог терезесін биіктетсеңіз, батырмалар етегінде қалады. Орналасудың ішіндегі орналасу -- қорапшаны жолдар мен бағандардан құрау тәсілі.

## Python-да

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

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `spacing` | `0` | Көрінетін екі еншілес виджет арасындағы бос жолдар. |
| `justify` | `"start"` | `start`, `center` немесе `end`: ешбірі ұлғаймағанда және олар бағанды толтырмағанда, еншілес виджеттер қай жерде тұрады. |

Әр еншілес виджетте орналасу оқитын екі стиль нұсқауы болады:

| Нұсқау | Әдепкі | Бұл не |
|---|---|---|
| `basis` | `0` | Еншілес виджет сұрайтын жолдар, бірінші кезекте, ретімен беріледі. |
| `grow` | `1` | Әр `basis` берілгеннен кейін қалған орындағы оның салмағы; `0` оны `basis` өлшемінде қалдырады. |

Жасырын еншілес виджет орын да, аралық та алмайды, сондықтан біреуін жасыру бос орынды жабады. Жолсыз қалған еншілес виджет өзінен алдыңғыларын қыспай, нөл жолға дейін шектеледі.

## Сондай-ақ қараңыз

- [`VerticalLayout` кітапхана анықтамалығында](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md#орналасулар)
