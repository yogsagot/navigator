<!-- source: 9e5d10a7bc22 -->
# GroupBox

Одинарна рамка із заголовком довкола пов'язаних елементів керування — такі рамки малювала *Системна інформація* у DOS Navigator: подання з рамкою з Turbo Vision із надписом на верхньому рядку. Вона ніколи не бере клавіатуру; це роблять елементи керування всередині неї.

![Групова рамка із заголовком Options довкола двох прапорців](../../en/widgets/shots/group-box.svg)

## У розмітці

Дочірні елементи розміщуються у власних координатах рамки; рамка займає крайній рядок і стовпчик з кожного боку, тож перша вільна клітинка — `x: 1`, `y: 1`.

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

## У Python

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

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `title` | `""` | Надпис на верхньому краї, за дві клітинки від кута, з пропуском з обох боків; фрагмент `~A~` малюється кольором гарячої клавіші. Порожній — без надпису. |

| Властивість стилю | Типово | Що це |
|---|---|---|
| `border` | `single` | Символи рамки: один із наборів символів рамок (`single`, `double`...). |

Її частини — `title` і `shortcut`, щоб таблиця стилів могла розфарбувати надпис і його позначену літеру.

## Див. також

- [`GroupBox` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Таблиці стилів](../06-stylesheets.md)
