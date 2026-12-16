<!-- source: 9e5d10a7bc22 -->
# GroupBox

Një kornizë e thjeshtë me titull rreth kontrolleve të lidhura, ashtu siç i vizatonte kutitë e tij *Informacion i
sistemit* i DOS Navigator: pamja me kornizë e Turbo Vision me një etiketë në rreshtin e saj të sipërm. Ajo kurrë nuk
merr tastierën; e marrin kontrollet brenda saj.

![Një kuti grupi me titullin Options rreth dy kutive të zgjedhjes](../../en/widgets/shots/group-box.svg)

## Në shënjim

Fëmijët vendosen në koordinatat e vetë kutisë; korniza zë rreshtin dhe kolonën e jashtme në secilën anë, kështu që
qeliza e parë e lirë është `x: 1`, `y: 1`.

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

## Në Python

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

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `title` | `""` | Titulli në skajin e sipërm, dy qeliza brenda, me një hapësirë në secilën anë; një pjesë `~A~` vizatohet me ngjyrën e shkurtores. Bosh: pa titull. |

| Vetia e stilit | Parazgjedhja | Çfarë është |
|---|---|---|
| `border` | `single` | Karakteret e kornizës: një nga grupet e karaktereve të kutive (`single`, `double`...). |

Pjesët e saj janë `title` dhe `shortcut`, që një fletë stili të ngjyrosë titullin dhe shkronjën e tij të shënuar.

## Shihni edhe

- [`GroupBox` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Fletët e stilit](../06-stylesheets.md)
