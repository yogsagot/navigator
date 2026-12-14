<!-- source: 9e5d10a7bc22 -->
# GroupBox

Единична рамка със заглавие около свързани контроли, каквито рисуваше *Системна информация* на DOS Navigator: рамкиран
изглед на Turbo Vision с надпис на горния си ред. Никога не взема клавиатурата; вземат я контролите вътре в него.

![Група със заглавие Options около две квадратчета за отметка](../../en/widgets/shots/group-box.svg)

## В маркирането

Дъщерните уиджети се поставят в собствените координати на групата; рамката заема външния ред и колона от всяка
страна, така че първата свободна клетка е `x: 1`, `y: 1`.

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

## В Python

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

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `title` | `""` | Надписът на горния ръб, две клетки навътре, с по един интервал от двете страни; участък `~A~` се рисува в цвета на бързия клавиш. Празен: без надпис. |

| Свойство на стила | По подразбиране | Какво е |
|---|---|---|
| `border` | `single` | Знаците на рамката: един от наборите знаци за рамки (`single`, `double`...). |

Частите му са `title` и `shortcut`, за да може стиловият лист да оцвети надписа и отбелязаната в него буква.

## Вижте също

- [`GroupBox` в справочника на библиотеката](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Стилови листове](../06-stylesheets.md)
