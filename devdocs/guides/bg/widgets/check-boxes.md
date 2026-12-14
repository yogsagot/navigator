<!-- source: ab11515117ab -->
# CheckBoxes

Колона от независими квадратчета за отметка, всяко включено или изключено: `TCheckBoxes` на Turbo Vision. Неговото
`value` е едно число, по един бит за всеки елемент, така че три квадратчета с отметка в първото и последното дават
`0b101`. [Cluster](cluster.md), както и [RadioButtons](radio-buttons.md).

![Три квадратчета за отметка в диалогов прозорец: първото и последното с отметка, средното в смесено състояние](../../en/widgets/shots/check-boxes.svg)

## В маркирането

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Задайте отметките от Python като число: `dialog.options.value = 0b101`.

## В Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Прочетете ги обратно по бит или по надпис:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` показва квадратчето като `[?]`, нито включено, нито изключено: един диалогов прозорец над няколко неща, които
се различават. Такъв бит е изключен във `value`. Натискане го прави включен; бит в `tristate` може отново да се върне
към `[?]`.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `items` | `[]` | Надписите, всеки с незадължителна буква `~A~`. |
| `value` | `0` | Квадратчетата с отметка, бит *i* за елемент *i*. |
| `mixed` | `0` | Квадратчетата, показани като `[?]`. |
| `tristate` | `0` | Квадратчетата, които натискане може да върне към `[?]`. |
| `sel` | `0` | Елементът, на който е клавиатурата; преместването му не слага отметка. |
| `enable_mask` | `-1` | Елементите, които могат да се променят, по един бит; изчистен бит прави елемента неактивен (сив). |
| `tooltips` | `[]` | Подсказката на всеки елемент, успоредно с `items`. |
| `checked` | | Надписите с отметка, без знаците `~` (само за четене). |

Редовете, които не се събират във `height`, продължават в следваща колона. Знаците следват `--marks` на приложението
(`[X]`, `[■]`...) или свойството на стила `look`.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Up, Down, Home, End | Преместват между елементите |
| Left, Right | Следващата колона, когато са няколко |
| Space | Слага или маха отметката на елемента |
| Alt+буква, буква | Слага или маха отметката на елемента, чийто надпис отбелязва тази буква |

Щракване слага или маха отметката на елемента под показалеца на мишката.

## Вижте също

- [`CheckBoxes` в справочника на библиотеката](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
