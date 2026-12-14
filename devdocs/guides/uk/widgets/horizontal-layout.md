<!-- source: c5561b764015 -->
# HorizontalLayout

Дочірні елементи поруч, зліва направо, кожен заввишки з компонування. Компонування саме обчислює ширину кожного дочірнього елемента, тож вони не задають ні `x`, ні `width`, ні `anchors`: кожен просить місце підказками стилю `basis` і `grow`. Компонування саме нічого не малює.

![Рядок пошуку: мітка, рядок введення, що займає решту, і кнопка](../../en/widgets/shots/horizontal-layout.svg)

## У розмітці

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

Розтягніть діалог — і зросте лише рядок введення. Дочірній елемент, який нічого не вказує, має `grow: 1` і ділить залишок порівну з сусідами. Правило таблиці стилів задає це одразу для цілого класу: `Dialog Button { basis: 10; grow: 0 }`.

Кожен дочірній елемент заввишки з компонування. Рядок має висоту в один рядок, тому кнопка `flat`: тіні кнопки потрібен другий рядок.

## У Python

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

Для вже створеного віджета `merge_style({"basis": 10, "grow": 0})` додає підказки до тих, що він уже має.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `spacing` | `0` | Порожні клітинки між двома видимими дочірніми елементами. |
| `justify` | `"start"` | `start`, `center` або `end`: де стоять дочірні елементи, коли жоден із них не росте і вони не заповнюють рядок. |

Кожен дочірній елемент несе дві підказки стилю, які читає компонування:

| Підказка | Типово | Що це |
|---|---|---|
| `basis` | `0` | Клітинки, які просить дочірній елемент; їх виділяють першими, по порядку. |
| `grow` | `1` | Його вага в тому, що лишається після виділення всіх базових розмірів; `0` залишає йому лише базовий розмір. |

Прихований дочірній елемент не отримує ні місця, ні проміжку. Зміна стилю чи приховування дочірнього елемента знову розміщує решту.

## Див. також

- [`HorizontalLayout` у довіднику бібліотеки](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md#компонування)
