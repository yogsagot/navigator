<!-- source: 61af99a2ba22 -->
# VerticalLayout

Çagalar biri-biriniň aşagynda, ýokardan aşak, her biri ýerleşiş bilen deň giňlikde. Ýerleşiş her çaganyň beýikligini özi hasaplaýar, şonuň üçin onuň çagalary `y`, `height` ýa-da `anchors` almaýar: her biri `basis` we `grow` stil maslahatlary bilen ýer soraýar. Ýerleşiş özi hiç zat çyzmaýar.

![Ýazgyly giriş setirlerinden ybarat sütün, onuň aşagynda bir hatar düwme](../../en/widgets/shots/vertical-layout.svg)

## Belgilemede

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

Galan ýeri alýan boş ýazgydan başga her çaganyň kesgitli `basis`-y we `grow: 0`-y bar: dialog penjiresini beýgeldiň, düwmeler aşakda galýar. Ýerleşişiň içindäki ýerleşiş setirlerden we sütünlerden guty gurmagyň ýoludyr.

## Python-da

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

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `spacing` | `0` | Iki görünýän çaganyň arasyndaky boş setirler. |
| `justify` | `"start"` | `start`, `center` ýa-da `end`: olaryň hiç biri ulalmaýan we sütüni doldurmaýan wagty çagalaryň durýan ýeri. |

Her çaga ýerleşişiň okaýan iki stil maslahatyny göterýär:

| Maslahat | Adaty baha | Näme |
|---|---|---|
| `basis` | `0` | Çaganyň soraýan setirleri, ilki we tertip boýunça berilýär. |
| `grow` | `1` | Her `basis` berlenden soň galan ýerdäki onuň agramy; `0` ony öz `basis`-ynda saklaýar. |

Gizlin çaga hiç hili ýer we aralyk almaýar, şonuň üçin birini gizlemek boşlugy ýapýar. Setirsiz galan çaga özünden öňkileri gysmagyň ýerine nola çenli kiçeldilýär.

## Şeýle hem serediň

- [`VerticalLayout` kitaphana salgylanmasynda](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md#ýerleşişler)
