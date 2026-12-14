<!-- source: 579f523063ca -->
# GridLayout

Дъщерни уиджети в еднакви клетки, с фиксиран брой колони на ширина, запълвани ред по ред. Сама тя не рисува нищо:
само разполага дъщерните си уиджети, затова е показана тук с цифрова клавиатура от бутони в диалогов прозорец.

![Диалогов прозорец с девет бутона в решетка три на три](../../en/widgets/shots/grid-layout.svg)

## В маркирането

Дъщерните уиджети не получават `x`, `y` или размер: подредбата дава на всеки клетка. Самата подредба се поставя като
всеки друг дъщерен уиджет на диалоговия прозорец.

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

## В Python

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

Дъщерен уиджет, добавен по-късно (`keys.add(...)`), или скрит (`button.visible = False`) пренарежда останалите:
скритият дъщерен уиджет не получава клетка.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `columns` | `1` | Колко клетки има на ред. Редовете са толкова, колкото са нужни за видимите дъщерни уиджети. |
| `spacing` | `0` | Празни клетки между две колони и между два реда. |

Всяка колона е широка колкото всяка друга и всеки ред е висок колкото всеки друг; клетките, останали от деленето,
отиват в последните колони и редове. Няма обединяване на клетки и размери по колони, а подсказките за стила `basis`
и `grow` на дъщерните уиджети се пренебрегват.

## Вижте също

- [`GridLayout` в справочника на библиотеката](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md#подредби)
