<!-- source: 9e5d10a7bc22 -->
# GroupBox

Pealkirjaga üksikraam seotud juhtelementide ümber, nagu DOS Navigatori *Süsteemiteave* oma kaste joonistas: Turbo
Visioni raamitud vaade, mille ülemisel real on silt. See ei võta kunagi klaviatuuri; seda teevad selle sees olevad
juhtelemendid.

![Rühmakast pealkirjaga Options kahe märkeruudu ümber](../../en/widgets/shots/group-box.svg)

## Märgistuses

Lapsed paigutatakse kasti enda koordinaatides; raam võtab mõlemal küljel välimise rea ja veeru, nii et esimene vaba
lahter on `x: 1`, `y: 1`.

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

## Pythonis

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

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `title` | `""` | Pealkiri ülemisel serval, kaks lahtrit sissepoole, kummalgi pool tühik; `~A~`-lõik joonistatakse kiirklahvi värviga. Tühi: pealkirja pole. |

| Stiiliomadus | Vaikimisi | Mis see on |
|---|---|---|
| `border` | `single` | Raami märgid: üks kastide märgistikest (`single`, `double`...). |

Selle osad on `title` ja `shortcut`, et stiilileht saaks värvida pealkirja ja selle esiletõstetud tähe.

## Vaata ka

- [`GroupBox` teegi teatmikus](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stiililehed](../06-stylesheets.md)
