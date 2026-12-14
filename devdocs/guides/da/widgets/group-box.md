<!-- source: 9e5d10a7bc22 -->
# GroupBox

En enkelt ramme med titel rundt om kontrolelementer, der hører sammen, sådan som DOS Navigators *Systeminformation*
tegnede sine bokse: Turbo Visions indrammede visning med en etiket på øverste linje. Den tager aldrig tastaturet; det
gør kontrolelementerne inde i den.

![En gruppeboks med titlen Options rundt om to afkrydsningsfelter](../../en/widgets/shots/group-box.svg)

## I markup

Børnene placeres i boksens egne koordinater; rammen optager den yderste række og kolonne på hver side, så den første
ledige celle er `x: 1`, `y: 1`.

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

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `title` | `""` | Teksten på den øverste kant, to celler inde, med en tom celle på hver side; et `~A~`-stykke tegnes i genvejsfarven. Tom: ingen tekst. |

| Stilegenskab | Standard | Hvad den er |
|---|---|---|
| `border` | `single` | Rammens tegn: et af boksenes tegnsæt (`single`, `double`...). |

Dens dele er `title` og `shortcut`, så et stylesheet kan farve teksten og dens markerede bogstav.

## Se også

- [`GroupBox` i biblioteksreferencen](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stylesheets](../06-stylesheets.md)
