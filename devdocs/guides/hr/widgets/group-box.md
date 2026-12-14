<!-- source: 9e5d10a7bc22 -->
# GroupBox

Jednostruki okvir s naslovom oko povezanih kontrola, kakvima je *Podaci o sustavu* DOS Navigatora crtao svoje
okvire: uokviren pogled iz Turbo Visiona s natpisom u gornjem retku. Nikad ne uzima tipkovnicu; uzimaju je kontrole
u njemu.

![Okvir grupe s naslovom Options oko dvaju potvrdnih okvira](../../en/widgets/shots/group-box.svg)

## U označavanju

Djeca se postavljaju u vlastitim koordinatama okvira; rub zauzima vanjski redak i stupac sa svake strane, pa je prva
slobodna ćelija `x: 1`, `y: 1`.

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

## U Pythonu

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

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `title` | `""` | Natpis na gornjem rubu, dvije ćelije unutra, s razmakom sa svake strane; niz `~A~` crta se bojom prečaca. Prazan: bez natpisa. |

| Svojstvo stila | Zadano | Što je |
|---|---|---|
| `border` | `single` | Znakovi okvira: jedan od skupova znakova za okvire (`single`, `double`...). |

Njegovi su dijelovi `title` i `shortcut`, kojima stilska tablica boji natpis i njegovo označeno slovo.

## Vidi također

- [`GroupBox` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stilske tablice](../06-stylesheets.md)
