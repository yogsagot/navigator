<!-- source: 9e5d10a7bc22 -->
# GroupBox

Viens rāmis ar virsrakstu ap saistītām vadīklām, kā DOS Navigator *Sistēmas informācija* zīmēja savus lodziņus: Turbo Vision ierāmēts skats ar uzrakstu augšējā līnijā. Tas nekad nesaņem tastatūru; to saņem vadīklas tajā.

![Grupas lodziņš ar virsrakstu Options ap divām izvēles rūtiņām](../../en/widgets/shots/group-box.svg)

## Iezīmēšanā

Bērnus novieto paša lodziņa koordinātās; rāmis aizņem ārējo rindu un kolonnu katrā pusē, tāpēc pirmā brīvā šūna ir `x: 1`, `y: 1`.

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

## Python kodā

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

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `title` | `""` | Paraksts uz augšējās malas, divas šūnas no stūra, ar atstarpi katrā pusē; posms `~A~` tiek zīmēts īsinājumtaustiņa krāsā. Tukšs: bez paraksta. |

| Stila īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `border` | `single` | Rāmja rakstzīmes: viena no rāmju rakstzīmju kopām (`single`, `double`...). |

Tā daļas ir `title` un `shortcut`, lai stila lapa varētu iekrāsot parakstu un tā iezīmēto burtu.

## Skatīt arī

- [`GroupBox` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stila lapas](../06-stylesheets.md)
