<!-- source: 9e5d10a7bc22 -->
# GroupBox

Címmel ellátott egyszeres keret összetartozó vezérlőelemek körül, ahogy a DOS Navigator *Rendszerinformáció*
ablaka rajzolta a dobozait: a Turbo Vision keretes nézete, a felső sorában egy címkével. Soha nem kapja meg a
billentyűzetet; a benne lévő vezérlőelemek kapják.

![Egy Options című csoportdoboz két jelölőnégyzet körül](../../en/widgets/shots/group-box.svg)

## A jelölőnyelvben

A gyermekek a doboz saját koordinátáiban helyezkednek el; a keret minden oldalon a külső sort és oszlopot foglalja
el, így az első szabad cella `x: 1`, `y: 1`.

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

## Pythonban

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

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `title` | `""` | A felirat a felső élen, két cellával beljebb, mindkét oldalán egy-egy szóközzel; egy `~A~` szakasz a gyorsbillentyű színével rajzolódik. Üresen: nincs felirat. |

| Stílustulajdonság | Alapérték | Mi ez |
|---|---|---|
| `border` | `single` | A keret karakterei: a dobozkarakterkészletek egyike (`single`, `double`...). |

A részei a `title` és a `shortcut`, hogy egy stíluslap kiszínezhesse a feliratot és annak megjelölt betűjét.

## Lásd még

- [`GroupBox` a könyvtári referenciában](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stíluslapok](../06-stylesheets.md)
