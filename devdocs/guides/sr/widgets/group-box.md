<!-- source: 9e5d10a7bc22 -->
# GroupBox

Једноструки оквир са насловом око сродних контрола, какве је цртао дијалог *Подаци о систему* програма DOS
Navigator: уоквирени приказ из Turbo Vision-а са натписом у горњем реду. Никада не прима тастатуру; примају је
контроле у њему.

![Оквир групе насловљен Options око два поља за потврду](../../en/widgets/shots/group-box.svg)

## У означавању

Деца се постављају у сопственим координатама оквира; оквир заузима спољни ред и колону са сваке стране, па је прва
слободна ћелија `x: 1`, `y: 1`.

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

## У Python-у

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

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `title` | `""` | Натпис на горњој ивици, две ћелије унутра, са празнином са обе стране; низ `~A~` исцртава се бојом пречице. Празан: нема натписа. |

| Својство стила | Подразумевано | Шта је |
|---|---|---|
| `border` | `single` | Знакови оквира: један од скупова знакова за оквире (`single`, `double`...). |

Његови делови су `title` и `shortcut`, да би табела стилова обојила натпис и његово означено слово.

## Видети такође

- [`GroupBox` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Табеле стилова](../06-stylesheets.md)
