<!-- source: 9e5d10a7bc22 -->
# GroupBox

Насловена единечна рамка околу поврзани контроли, како што DOS Navigator ги црташе своите кутии во *Информации за
системот*: врамениот поглед на Turbo Vision со ознака на горниот ред. Никогаш не ја зема тастатурата; тоа го прават
контролите во неа.

![Рамка за група насловена Options околу две полиња за избор](../../en/widgets/shots/group-box.svg)

## Во јазикот за означување

Децата се поставуваат во сопствените координати на кутијата; рамката го зема надворешниот ред и колона од секоја
страна, па првата слободна ќелија е `x: 1`, `y: 1`.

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

## Во Python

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

| Својство | Основно | Што е |
|---|---|---|
| `title` | `""` | Натписот на горниот раб, две ќелии навнатре, со празно место од двете страни; низата `~A~` се црта во бојата за кратенка. Празен: нема натпис. |

| Својство на стилот | Основно | Што е |
|---|---|---|
| `border` | `single` | Знаците на рамката: еден од множествата знаци за кутии (`single`, `double`...). |

Неговите делови се `title` и `shortcut`, за листот со стилови да ги обои натписот и неговата означена буква.

## Видете исто така

- [`GroupBox` во референцата за библиотеката](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Листови со стилови](../06-stylesheets.md)
