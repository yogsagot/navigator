<!-- source: 9e5d10a7bc22 -->
# GroupBox

Одинарная рамка с заголовком вокруг связанных элементов управления, как рисовала свои рамки *Системная информация*
DOS Navigator: рамочное представление Turbo Vision с меткой на верхней строке. Сама она никогда не получает
клавиатуру; её получают элементы управления внутри.

![Группа с заголовком Options вокруг двух флажков](../../en/widgets/shots/group-box.svg)

## В разметке

Дочерние элементы размещаются в собственных координатах рамки; рамка занимает крайнюю строку и столбец с каждой
стороны, так что первая свободная ячейка — `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## На Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `title` | `""` | Подпись на верхней кромке, через две ячейки от угла, с пробелом с каждой стороны; участок `~A~` рисуется цветом быстрой клавиши. Пустое значение: без подписи. |

| Свойство стиля | По умолчанию | Что это |
|---|---|---|
| `border` | `single` | Символы рамки: один из наборов символов рамок (`single`, `double`...). |

Её части — `title` и `shortcut`, чтобы таблица стилей могла раскрасить подпись и её отмеченную букву.

## См. также

- [`GroupBox` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Таблицы стилей](../06-stylesheets.md)
