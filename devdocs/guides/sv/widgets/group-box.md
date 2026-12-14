<!-- source: 9e5d10a7bc22 -->
# GroupBox

En enkel ram med titel runt kontroller som hör ihop, som DOS Navigators *Systeminformation* ritade sina rutor: Turbo
Visions inramade vy med en etikett på översta raden. Den tar aldrig tangentbordet; det gör kontrollerna inuti den.

![En gruppruta med titeln Options runt två kryssrutor](../../en/widgets/shots/group-box.svg)

## I märkspråket

Barnen placeras i rutans egna koordinater; ramen tar den yttre raden och kolumnen på varje sida, så den första lediga
cellen är `x: 1`, `y: 1`.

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

## I Python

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

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `title` | `""` | Rubriken på överkanten, två celler in, med ett blanksteg på var sida; en `~A~`-följd ritas i genvägsfärgen. Tom: ingen rubrik. |

| Stilegenskap | Standard | Vad det är |
|---|---|---|
| `border` | `single` | Ramens tecken: en av ramteckenuppsättningarna (`single`, `double`...). |

Dess delar är `title` och `shortcut`, så att en formatmall kan färga rubriken och dess markerade bokstav.

## Se även

- [`GroupBox` i biblioteksreferensen](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Formatmallar](../06-stylesheets.md)
