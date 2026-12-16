<!-- source: 9e5d10a7bc22 -->
# GroupBox

Чаҳорчӯбаи якхаттаи унвондор дар гирди унсурҳои идоракунии ба ҳам алоқаманд, чунон ки *Маълумоти система*-и DOS
Navigator қуттиҳояшро мекашид: намуди чаҳорчӯбадори Turbo Vision бо нишона дар сатри болоии он. Он ҳеҷ гоҳ
клавиатураро намегирад; унсурҳои идоракунии дохили он мегиранд.

![Чаҳорчӯбаи гурӯҳ бо унвони Options дар гирди ду қуттии интихоб](../../en/widgets/shots/group-box.svg)

## Дар нишонагузорӣ

Фарзандон дар координатаҳои худи қуттӣ ҷойгир мешаванд; чаҳорчӯба аз ҳар тараф сатр ва сутуни берунаро мегирад,
бинобар ин ҳуҷайраи холии аввалин `x: 1`, `y: 1` аст.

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

## Дар Python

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

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `title` | `""` | Навиштаҷот дар канори болоӣ, ду ҳуҷайра дарунтар, бо фосилаи холӣ аз ду тараф; қисми `~A~` бо ранги тугмаи тез кашида мешавад. Холӣ: бе навиштаҷот. |

| Хосияти услуб | Пешфарз | Чист |
|---|---|---|
| `border` | `single` | Аломатҳои чаҳорчӯба: яке аз маҷмӯаҳои аломатҳои қуттӣ (`single`, `double`...). |

Қисмҳои он `title` ва `shortcut` мебошанд, то ҷадвали услубҳо навиштаҷот ва ҳарфи нишондодаи онро ранг кунад.

## Инчунин нигаред

- [`GroupBox` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Ҷадвалҳои услубҳо](../06-stylesheets.md)
