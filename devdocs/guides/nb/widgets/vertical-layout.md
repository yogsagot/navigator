<!-- source: 61af99a2ba22 -->
# VerticalLayout

Barn under hverandre, fra toppen og ned, hvert like bredt som oppsettet. Oppsettet regner ut hvert barns høyde, så
barna tar ingen `y`, `height` eller `anchors`: hvert ber om plass med stilhintene `basis` og `grow`. Et oppsett
tegner ingenting selv.

![En kolonne inndatalinjer med etiketter og en rad knapper nederst](../../en/widgets/shots/vertical-layout.svg)

## I markering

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

Hvert barn har en fast basis og `grow: 0` unntatt den tomme etiketten, som tar det som er igjen: gjør dialogboksen
høyere, og knappene blir stående nederst. Et oppsett inni et oppsett er slik en boks bygges av rader og kolonner.

## I Python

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

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `spacing` | `0` | Tomme rader mellom to synlige barn. |
| `justify` | `"start"` | `start`, `center` eller `end`: hvor barna står når ingen av dem vokser og de ikke fyller kolonnen. |

Hvert barn har to stilhint, som oppsettet leser:

| Hint | Standard | Hva det er |
|---|---|---|
| `basis` | `0` | Radene barnet ber om, tildelt først, i rekkefølge. |
| `grow` | `1` | Vekten i det som er igjen når hver basis er tildelt; `0` holder det på sin basis. |

Et skjult barn får ingen plass og ingen avstand, så å skjule ett lukker gapet. Et barn som ikke får noen rader igjen,
begrenses til ingen i stedet for å klemme dem før seg.

## Se også

- [`VerticalLayout` i bibliotekreferansen](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md#oppsett)
