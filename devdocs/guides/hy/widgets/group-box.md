<!-- source: 9e5d10a7bc22 -->
# GroupBox

Վերնագրով միագիծ շրջանակ՝ իրար հետ կապված կառավարման տարրերի շուրջը, ինչպես DOS Navigator-ի *Համակարգի տեղեկություն*-ն էր նկարում իր տուփերը․ Turbo Vision-ի շրջանակով տեսքը՝ վերին գծի վրա պիտակով։ Այն երբեք ստեղնաշարը չի վերցնում, վերցնում են ներսի կառավարման տարրերը։

![Options վերնագրով խմբի շրջանակ երկու նշատուփի շուրջը](../../en/widgets/shots/group-box.svg)

## Նշագրման մեջ

Զավակները տեղադրվում են շրջանակի սեփական կոորդինատներով․ շրջանակը զբաղեցնում է արտաքին շարքը և սյունակը յուրաքանչյուր կողմից, այնպես որ առաջին ազատ բջիջը `x: 1`, `y: 1` է։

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

## Python-ում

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

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `title` | `""` | Մակագրությունը վերին եզրի վրա՝ երկու բջիջ ներս, երկու կողմից բացատով․ `~A~` հատվածը նկարվում է արագ ստեղնի գույնով։ Դատարկ՝ առանց մակագրության։ |

| Ոճի հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `border` | `single` | Շրջանակի նիշերը՝ շրջանակների նիշերի հավաքածուներից մեկը (`single`, `double`...)։ |

Նրա մասերն են `title`-ը և `shortcut`-ը, որպեսզի ոճերի աղյուսակը գունավորի մակագրությունը և նրա նշված տառը։

## Տե՛ս նաև

- [`GroupBox` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Ոճերի աղյուսակներ](../06-stylesheets.md)
