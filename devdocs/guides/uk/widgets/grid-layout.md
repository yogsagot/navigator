<!-- source: 579f523063ca -->
# GridLayout

Дочірні віджети в однакових клітинках, у фіксовану кількість стовпців завширшки, заповнені рядок за рядком. Сам він
нічого не малює: він лише розміщує свої дочірні віджети, тому тут його показано з цифровою клавіатурою з кнопок у
діалозі.

![Діалог із дев'ятьма кнопками в сітці три на три](../../en/widgets/shots/grid-layout.svg)

## У розмітці

Дочірні віджети не мають `x`, `y` чи розміру: компонування дає кожному клітинку. Саме компонування розміщують, як
будь-який інший дочірній віджет діалогу.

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

## У Python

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

Дочірній віджет, доданий пізніше (`keys.add(...)`), або прихований (`button.visible = False`) перевпорядковує решту:
прихований віджет клітинки не отримує.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `columns` | `1` | Скільки клітинок у рядку. Рядків стільки, скільки потрібно видимим дочірнім віджетам. |
| `spacing` | `0` | Порожні клітинки між двома стовпцями та між двома рядками. |

Кожен стовпець такий самий завширшки, як усі інші, і кожен рядок такий самий заввишки; клітинки, що лишаються після
ділення, дістаються останнім стовпцям і рядкам. Об'єднаних клітинок і розмірів для окремих стовпців немає, а
підказки `basis` і `grow` дочірніх віджетів ігноруються.

## Див. також

- [`GridLayout` у довіднику бібліотеки](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md#компонування)
