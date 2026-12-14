<!-- source: 579f523063ca -->
# GridLayout

Деца у једнаким ћелијама, у сталном броју колона, попуњена ред по ред. Сам ништа не исцртава: само поставља своју
децу, па је овде приказан како држи тастатуру од дугмади у дијалогу.

![Дијалог са девет дугмади у мрежи три пута три](../../en/widgets/shots/grid-layout.svg)

## У означавању

Деца не добијају `x`, `y` ни величину: распоред свакоме даје ћелију. Сам распоред се поставља као свако друго дете
дијалога.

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

## У Python-у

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

Дете додато касније (`keys.add(...)`) или сакривено (`button.visible = False`) поново распоређује остале: сакривено
дете не добија ћелију.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `columns` | `1` | Колико ћелија има у реду. Редова има онолико колико је потребно видљивој деци. |
| `spacing` | `0` | Празне ћелије између две колоне и између два реда. |

Свака колона је широка колико и свака друга, а сваки ред висок колико и сваки други; ћелије које дељење остави
вишак иду последњим колонама и редовима. Нема спајања ћелија ни величина по колони, а наговештаји деце `basis` и
`grow` се занемарују.

## Видети такође

- [`GridLayout` у референтном приручнику библиотеке](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md#распореди)
