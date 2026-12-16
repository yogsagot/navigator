<!-- source: 579f523063ca -->
# GridLayout

Фарзандон дар ҳуҷайраҳои баробар, ба паҳнои шумораи собити сутунҳо, сатр ба сатр пур карда мешаванд. Худаш ҳеҷ чиз намекашад: танҳо фарзандонашро ҷойгир мекунад, бинобар ин дар ин ҷо он ҳамчун нигоҳдорандаи клавиатураи рақамии тугмаҳо дар равзанаи гуфтугӯ нишон дода шудааст.

![Равзанаи гуфтугӯ бо нӯҳ тугма дар тӯри се ба се](../../en/widgets/shots/grid-layout.svg)

## Дар нишонагузорӣ

Фарзандон `x`, `y` ё андоза намегиранд: ҷойгиркунӣ ба ҳар кадом ҳуҷайра медиҳад. Худи ҷойгиркунӣ мисли ҳар фарзанди дигари равзанаи гуфтугӯ ҷойгир карда мешавад.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Дар Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Фарзанде, ки баъдтар илова шудааст (`keys.add(...)`) ё пинҳон шудааст (`button.visible = False`), боқимондаҳоро аз нав ҷойгир мекунад: фарзанди пинҳон ҳуҷайра намегирад.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `columns` | `1` | Дар як сатр чанд ҳуҷайра. Сатрҳо он қадар зиёданд, ки фарзандони намоён лозим доранд. |
| `spacing` | `0` | Ҳуҷайраҳои холӣ байни ду сутун ва байни ду сатр. |

Ҳар сутун ба андозаи ҳар сутуни дигар паҳн ва ҳар сатр ба андозаи ҳар сатри дигар баланд аст; ҳуҷайраҳое, ки аз тақсим боқӣ мемонанд, ба сутунҳо ва сатрҳои охирин мераванд. Паҳншавӣ ба якчанд ҳуҷайра ва андозаҳои алоҳидаи сутунҳо нест ва ишораҳои `basis` ва `grow`-и фарзандон нодида гирифта мешаванд.

## Инчунин нигаред

- [`GridLayout` дар маълумотномаи китобхона](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md#ҷойгиркуниҳо)
