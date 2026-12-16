<!-- source: 9e5d10a7bc22 -->
# GroupBox

Vīnkuoršs ruomis ar viersrokstu ap saisteitom vadeiklom, taids, kaidus zeimēja DOS Navigator *Sistemys informaceja*: Turbo Vision ruomī īlykts skots ar parakstu iz juo viersejuos rindys. Jis nikod napajem tastaturu; tū dora vadeiklys juo īškā.

![Grupys ruomis ar parakstu Options ap diviem atzeimes laukim](../../en/widgets/shots/group-box.svg)

## Īzeimēšonā

Bārni teik nūlykti poša ruoma koordinatuos; ruomis aizjem uorejū rindu i stuobu kotrā pusē, tuo ka pyrmuo breivuo šyuna ir `x: 1`, `y: 1`.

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

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `title` | `""` | Paraksts iz viersejuo kraja, divejis šyunys nu molys, ar tukšumu obejuos pusēs; `~A~` daļa teik zeimāta tausteņa (shortcut) kruosā. Tukšs: bez paraksta. |

| Stila eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `border` | `single` | Ruoma zeimis: vīna nu lūdzeņa zeimu kūpu (`single`, `double`...). |

Juo daļys ir `title` i `shortcut`, kab stilu lopa varātu nūkruosuot parakstu i juo izcaltū burtu.

## Verīs ari

- [`GroupBox` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stilu lopys](../06-stylesheets.md)
