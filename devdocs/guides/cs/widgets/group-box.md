<!-- source: 9e5d10a7bc22 -->
# GroupBox

Jednoduchý rámeček s titulkem kolem souvisejících ovládacích prvků, jak své rámečky kreslilo okno *Informace o
systému* v DOS Navigatoru: zarámovaný pohled z Turbo Vision s popiskem na horním řádku. Nikdy nepřebírá klávesnici;
tu přebírají ovládací prvky uvnitř.

![Rámeček skupiny s titulkem Options kolem dvou zaškrtávacích polí](../../en/widgets/shots/group-box.svg)

## Ve značkování

Potomci se umísťují v souřadnicích samotného rámečku; rámeček zabírá krajní řádek a sloupec na každé straně, takže
první volná buňka je `x: 1`, `y: 1`.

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

## V Pythonu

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

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `title` | `""` | Popisek na horním okraji, dvě buňky od rohu, s mezerou po obou stranách; úsek `~A~` se kreslí barvou klávesové zkratky. Prázdný: žádný popisek. |

| Vlastnost stylu | Výchozí | Co to je |
|---|---|---|
| `border` | `single` | Znaky rámečku: jedna ze sad rámečkových znaků (`single`, `double`...). |

Jeho části jsou `title` a `shortcut`, aby šablona stylů mohla obarvit popisek a jeho označené písmeno.

## Viz také

- [`GroupBox` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Šablony stylů](../06-stylesheets.md)
