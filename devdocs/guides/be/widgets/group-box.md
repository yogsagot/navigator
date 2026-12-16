<!-- source: 9e5d10a7bc22 -->
# GroupBox

Адзінарная рамка з загалоўкам вакол звязаных элементаў кіравання — так у DOS Navigator *Звесткі пра сістэму* маляваў свае блокі: від з рамкай з Turbo Vision з подпісам на верхнім радку. Ён ніколі не бярэ клавіятуру; яе бяруць элементы кіравання ўнутры.

![Рамка групы з загалоўкам Options вакол двух сцяжкоў](../../en/widgets/shots/group-box.svg)

## У разметцы

Даччыныя віджэты размяшчаюцца ва ўласных каардынатах рамкі; рамка займае крайні радок і слупок з кожнага боку, так што першая вольная клетка — `x: 1`, `y: 1`.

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

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `title` | `""` | Подпіс на верхнім краі, з адступам у дзве клеткі і прабелам з абодвух бакоў; урывак `~A~` малюецца колерам гарачай клавішы. Пусты — подпісу няма. |

| Уласцівасць стылю | Па змаўчанні | Што гэта |
|---|---|---|
| `border` | `single` | Сімвалы рамкі: адзін з набораў сімвалаў рамак (`single`, `double`...). |

Яго часткі — `title` і `shortcut`, каб табліца стыляў магла афарбаваць подпіс і яго пазначаную літару.

## Глядзіце таксама

- [`GroupBox` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Табліцы стыляў](../06-stylesheets.md)
