<!-- source: 9e5d10a7bc22 -->
# GroupBox

Jednoduchý rámik s titulkom okolo súvisiacich ovládacích prvkov, ako kreslilo svoje rámčeky okno *Informácie o
systéme* DOS Navigatora: orámovaný pohľad Turbo Vision s menovkou na hornom riadku. Nikdy neprevezme klávesnicu;
preberajú ju ovládacie prvky v ňom.

![Skupinový rámik s titulkom Options okolo dvoch začiarkavacích políčok](../../en/widgets/shots/group-box.svg)

## V značkovaní

Potomkovia sa umiestňujú vo vlastných súradniciach rámika; rám zaberá krajný riadok a stĺpec na každej strane, takže
prvá voľná bunka je `x: 1`, `y: 1`.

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

## V Pythone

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

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `title` | `""` | Popis na hornom okraji, dve bunky dnu, s medzerou z oboch strán; úsek `~A~` sa kreslí farbou klávesovej skratky. Prázdny: bez popisu. |

| Vlastnosť štýlu | Predvolená hodnota | Čo to je |
|---|---|---|
| `border` | `single` | Znaky rámu: jedna zo znakových sád rámikov (`single`, `double`...). |

Jeho časti sú `title` a `shortcut`, aby šablóna štýlov mohla zafarbiť popis a jeho označené písmeno.

## Pozri tiež

- [`GroupBox` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Šablóny štýlov](../06-stylesheets.md)
