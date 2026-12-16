<!-- source: 61af99a2ba22 -->
# VerticalLayout

Фарзандон яке зери дигаре, аз боло ба поён, ҳар кадом ба паҳнои ҷойгиркунӣ. Ҷойгиркунӣ баландии ҳар фарзандро худаш
ҳисоб мекунад, бинобар ин фарзандонаш `y`, `height` ё `anchors` намегиранд: ҳар кадом бо ишораҳои услуби `basis` ва
`grow` ҷой мепурсад. Ҷойгиркунӣ худаш ҳеҷ чиз намекашад.

![Сутуни сатрҳои вориди нишонадор бо қатори тугмаҳо дар поёни он](../../en/widgets/shots/vertical-layout.svg)

## Дар нишонагузорӣ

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

Ҳар фарзанд андозаи асосии собит ва `grow: 0` дорад, ба ҷуз нишонаи холӣ, ки боқимондаро мегирад: равзанаи гуфтугӯро
баландтар кунед, ва тугмаҳо дар поён мемонанд. Ҷойгиркунӣ дар дохили ҷойгиркунӣ роҳи сохтани қуттӣ аз сатрҳо ва
сутунҳост.

## Дар Python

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

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `spacing` | `0` | Сатрҳои холӣ байни ду фарзанди намоён. |
| `justify` | `"start"` | `start`, `center` ё `end`: фарзандон дар куҷо меистанд, вақте ки ҳеҷ кадомашон калон намешавад ва онҳо сутунро пур намекунанд. |

Ҳар фарзанд ду ишораи услуб дорад, ки ҷойгиркунӣ онҳоро мехонад:

| Ишора | Пешфарз | Чист |
|---|---|---|
| `basis` | `0` | Сатрҳое, ки фарзанд мепурсад; аввал, бо тартиб дода мешаванд. |
| `grow` | `1` | Вазни он дар боқимонда, пас аз он ки андозаи асосии ҳама дода шуд; `0` онро дар андозаи асосиаш нигоҳ медорад. |

Фарзанди пинҳон на ҷой мегирад ва на фосила, бинобар ин пинҳон кардани яке холигиро мебандад. Фарзанде, ки барояш
сатре намонд, ба сифр маҳдуд карда мешавад, на он ки фарзандони пеш аз худро фишор диҳад.

## Инчунин нигаред

- [`VerticalLayout` дар маълумотномаи китобхона](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md#ҷойгиркуниҳо)
