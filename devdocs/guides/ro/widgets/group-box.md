<!-- source: 9e5d10a7bc22 -->
# GroupBox

Un cadru simplu cu titlu în jurul unor controale înrudite, așa cum își desena casetele *Informații sistem* din DOS
Navigator: vederea încadrată din Turbo Vision, cu o etichetă pe linia de sus. Nu primește niciodată tastatura; o
primesc controalele din interiorul ei.

![O casetă de grup cu titlul Options în jurul a două casete de bifare](../../en/widgets/shots/group-box.svg)

## În marcaj

Copiii sunt așezați în coordonatele proprii ale casetei; cadrul ocupă rândul și coloana exterioare de pe fiecare parte,
așa că prima celulă liberă este `x: 1`, `y: 1`.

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

## În Python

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

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `title` | `""` | Titlul de pe marginea de sus, la două celule de colț, cu un spațiu de fiecare parte; o secvență `~A~` este desenată în culoarea scurtăturii. Gol: fără titlu. |

| Proprietate de stil | Implicit | Ce este |
|---|---|---|
| `border` | `single` | Caracterele cadrului: unul dintre seturile de caractere pentru casete (`single`, `double`...). |

Părțile ei sunt `title` și `shortcut`, pentru ca o foaie de stil să coloreze titlul și litera lui marcată.

## Vedeți și

- [`GroupBox` în referința bibliotecii](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Foi de stil](../06-stylesheets.md)
