<!-- source: 9e5d10a7bc22 -->
# GroupBox

Байланыштуу башкаруу элементтерин курчаган, аталышы бар жалгыз рамка, DOS Navigator'дун *Система жөнүндө маалымат*
терезеси өз кутуларын тарткандай: үстүңкү сабында белгиси бар Turbo Vision'дун рамкалуу көрүнүшү. Ал эч качан
клавиатураны албайт; анын ичиндеги башкаруу элементтери алат.

![Эки желекчени курчаган, Options деген аталышы бар топтук рамка](../../en/widgets/shots/group-box.svg)

## Белгилөөдө

Балдар рамканын өз координаттарында жайгаштырылат; рамка ар бир жагындагы четки сапты жана мамычаны ээлейт, ошондуктан
биринчи бош уяча — `x: 1`, `y: 1`.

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

## Python'до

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

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `title` | `""` | Үстүңкү четтеги, эки уяча ичкериде, эки жагында бош орду бар аталыш; `~A~` бөлүгү тез баскычтын түсү менен тартылат. Бош болсо: аталыш жок. |

| Стиль касиети | Демейки | Эмне |
|---|---|---|
| `border` | `single` | Рамканын символдору: кутулардын символ топтомдорунун бири (`single`, `double`...). |

Анын бөлүктөрү — `title` жана `shortcut`, стилдер таблицасы аталышты жана анын белгиленген тамгасын боёшу үчүн.

## Ошондой эле караңыз

- [`GroupBox` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Стилдер таблицалары](../06-stylesheets.md)
