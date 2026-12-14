<!-- source: 9e5d10a7bc22 -->
# GroupBox

Enojni okvir z naslovom okrog povezanih kontrolnikov, kakršne je imelo okno *Podatki o sistemu* v DOS Navigatorju: okvirjen
pogled Turbo Visiona z oznako na zgornji vrstici. Tipkovnice nikoli ne prevzame; to storijo kontrolniki v njem.

![Skupinski okvir z naslovom Options okrog dveh potrditvenih polj](../../en/widgets/shots/group-box.svg)

## V oznakah

Otroci so postavljeni v lastnih koordinatah okvirja; okvir zasede zunanjo vrstico in stolpec na vsaki strani, zato je
prva prosta celica `x: 1`, `y: 1`.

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

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `title` | `""` | Napis na zgornjem robu, dve celici navznoter, s presledkom na vsaki strani; zaporedje `~A~` se izriše v barvi bližnjice. Prazen: brez napisa. |

| Slogovna lastnost | Privzeto | Kaj je |
|---|---|---|
| `border` | `single` | Znaki okvirja: eden od naborov za okvirje (`single`, `double`...). |

Njegova dela sta `title` in `shortcut`, da slogovna datoteka pobarva napis in njegovo označeno črko.

## Glejte tudi

- [`GroupBox` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Slogovne datoteke](../06-stylesheets.md)
