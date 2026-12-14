<!-- source: 61af99a2ba22 -->
# VerticalLayout

Watoto mmoja chini ya mwingine, kutoka juu kwenda chini, kila mmoja akiwa na upana sawa na muundo (layout). Muundo hukokotoa urefu wa kila mtoto, kwa hiyo watoto wake hawapokei `y`, `height` wala `anchors`: kila mmoja huomba nafasi kwa vidokezo vya mtindo `basis` na `grow`. Muundo hauchori chochote wenyewe.

![Safu wima ya mistari ya ingizo yenye lebo na safu ya vitufe chini yake](../../en/widgets/shots/vertical-layout.svg)

## Katika markup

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

Kila mtoto ana basis isiyobadilika na `grow: 0` isipokuwa lebo tupu, ambayo huchukua kilichobaki: ongeza urefu wa kisanduku cha mazungumzo na vitufe hubaki chini. Muundo ndani ya muundo ndivyo kisanduku kinavyojengwa kwa safu na safu wima.

## Katika Python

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

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `spacing` | `0` | Safu tupu kati ya watoto wawili wanaoonekana. |
| `justify` | `"start"` | `start`, `center` au `end`: mahali watoto wanapokaa wakati hakuna kati yao anayekua na hawajazi safu wima. |

Kila mtoto hubeba vidokezo viwili vya mtindo, vinavyosomwa na muundo:

| Kidokezo cha muundo | Chaguomsingi | Ni nini |
|---|---|---|
| `basis` | `0` | Safu ambazo mtoto huomba, hutolewa kwanza, kwa mpangilio. |
| `grow` | `1` | Uzito wake katika kilichobaki baada ya kila basis kutolewa; `0` humbakiza kwenye basis yake. |

Mtoto aliyefichwa hapati nafasi wala spacing, kwa hiyo kumficha mmoja hufunga pengo. Mtoto aliyebaki bila safu yoyote hubanwa hadi sifuri badala ya kuwabana wale walio kabla yake.

## Tazama pia

- [`VerticalLayout` katika marejeo ya maktaba](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md#miundo)
