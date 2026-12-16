<!-- source: c5561b764015 -->
# HorizontalLayout

Фарзандон паҳлӯ ба паҳлӯ, аз чап ба рост, ҳар кадом ба баландии ҷойгиркунӣ. Ҷойгиркунӣ паҳнои ҳар фарзандро худаш
ҳисоб мекунад, бинобар ин фарзандонаш `x`, `width` ё `anchors` намегиранд: ҳар кадом бо ишораҳои услуби `basis` ва
`grow` ҷой мепурсад. Ҷойгиркунӣ худаш ҳеҷ чиз намекашад.

![Сатри ҷустуҷӯ: нишона, сатри вориде, ки ҷойи боқимондаро мегирад, ва тугма](../../en/widgets/shots/horizontal-layout.svg)

## Дар нишонагузорӣ

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Равзанаи гуфтугӯро кашида дароз кунед, ва танҳо сатри ворид калон мешавад. Фарзанде, ки ҳеҷ чиз намегӯяд, `grow: 1`
дорад ва боқимондаро бо бародаронаш баробар тақсим мекунад. Қоидаи ҷадвали услубҳо инро якбора барои тамоми синф
мегӯяд: `Dialog Button { basis: 10; grow: 0 }`.

Ҳар фарзанд ба баландии ҷойгиркунӣ аст. Сатр як ҳуҷайра баланд аст, бинобар ин тугма `flat` аст, зеро сояи тугма
сатри дуюмро талаб мекунад.

## Дар Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Дар виҷете, ки аллакай сохта шудааст, `merge_style({"basis": 10, "grow": 0})` ишораҳоро ба он чи дорад илова
мекунад.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `spacing` | `0` | Ҳуҷайраҳои холӣ байни ду фарзанди намоён. |
| `justify` | `"start"` | `start`, `center` ё `end`: фарзандон дар куҷо меистанд, вақте ки ҳеҷ кадомашон калон намешавад ва онҳо сатрро пур намекунанд. |

Ҳар фарзанд ду ишораи услуб дорад, ки ҷойгиркунӣ онҳоро мехонад:

| Ишора | Пешфарз | Чист |
|---|---|---|
| `basis` | `0` | Ҳуҷайраҳое, ки фарзанд мепурсад; аввал, бо тартиб дода мешаванд. |
| `grow` | `1` | Вазни он дар боқимонда, пас аз он ки андозаи асосии ҳама дода шуд; `0` онро дар андозаи асосиаш нигоҳ медорад. |

Фарзанди пинҳон на ҷой мегирад ва на фосила. Аз нав услуб додан ё пинҳон кардани фарзанд боқимондаро аз нав ҷойгир
мекунад.

## Инчунин нигаред

- [`HorizontalLayout` дар маълумотномаи китобхона](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md#ҷойгиркуниҳо)
