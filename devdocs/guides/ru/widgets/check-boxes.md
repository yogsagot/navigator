<!-- source: ab11515117ab -->
# CheckBoxes

Столбец независимых флажков «вкл/выкл»: `TCheckBoxes` из Turbo Vision. Его `value` — одно число, по биту на пункт,
так что три флажка, у которых отмечены первый и последний, читаются как `0b101`. Это [Cluster](cluster.md), как и
[RadioButtons](radio-buttons.md).

![Три флажка в диалоге: первый и последний отмечены, средний в неопределённом состоянии](../../en/widgets/shots/check-boxes.svg)

## В разметке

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

Начальные отметки задаются из Python числом: `dialog.options.value = 0b101`.

## На Python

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

Прочитать их обратно можно по биту или по подписи:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` показывает флажок как `[?]`, ни включённым, ни выключенным: один диалог над несколькими объектами, которые
расходятся. Такой бит в `value` сброшен. Нажатие переводит его во включённое состояние; бит из `tristate` может снова
вернуться к `[?]`.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `items` | `[]` | Подписи, каждая с необязательной буквой `~A~`. |
| `value` | `0` | Отмеченные флажки, бит *i* для пункта *i*. |
| `mixed` | `0` | Флажки, показанные как `[?]`. |
| `tristate` | `0` | Флажки, которые нажатие может вернуть к `[?]`. |
| `sel` | `0` | Пункт, на котором клавиатура; его перемещение ничего не отмечает. |
| `enable_mask` | `-1` | Пункты, которые можно менять, по биту на каждый; сброшенный бит делает пункт серым. |
| `tooltips` | `[]` | Подсказка каждого пункта, в соответствии с `items`. |
| `checked` | | Отмеченные подписи без меток `~` (только для чтения). |

Строки сверх того, что вмещает `height`, продолжаются в следующем столбце. Метки следуют параметру приложения
`--marks` (`[X]`, `[■]`...) или свойству стиля `look`.

## Клавиши

| Клавиша | Что делает |
|---|---|
| Up, Down, Home, End | Перемещение между пунктами |
| Left, Right | Следующий столбец, если их несколько |
| Space | Отметить пункт или снять отметку |
| Alt+буква, буква | Отметить или снять отметку с пункта, в подписи которого отмечена эта буква |

Щелчок отмечает пункт под указателем.

## См. также

- [`CheckBoxes` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
