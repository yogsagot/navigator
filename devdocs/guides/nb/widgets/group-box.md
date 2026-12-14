<!-- source: 9e5d10a7bc22 -->
# GroupBox

En enkel ramme med tittel rundt kontroller som hører sammen, slik DOS Navigators *Systeminformasjon* tegnet boksene
sine: Turbo Visions innrammede visning med en etikett på den øverste linjen. Den tar aldri tastaturet; det gjør
kontrollene inni den.

![En gruppeboks med tittelen Options rundt to avmerkingsbokser](../../en/widgets/shots/group-box.svg)

## I markering

Barna plasseres i boksens egne koordinater; rammen tar den ytterste raden og kolonnen på hver side, så den første
ledige cellen er `x: 1`, `y: 1`.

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

| Egenskap | Standard | Hva den er |
|---|---|---|
| `title` | `""` | Teksten på den øverste kanten, to celler inn, med et mellomrom på hver side; en `~A~`-sekvens tegnes i hurtigtastfargen. Tom: ingen tekst. |

| Stilegenskap | Standard | Hva den er |
|---|---|---|
| `border` | `single` | Rammens tegn: ett av boksenes tegnsett (`single`, `double`...). |

Delene er `title` og `shortcut`, slik at et stilark kan farge teksten og den merkede bokstaven.

## Se også

- [`GroupBox` i bibliotekreferansen](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stilark](../06-stylesheets.md)
