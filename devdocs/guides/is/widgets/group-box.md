<!-- source: 9e5d10a7bc22 -->
# GroupBox

Einfaldur rammi með titli utan um skyldar stýringar, eins og *Kerfisupplýsingar* í DOS Navigator teiknuðu kassana
sína: innrammaða sýnin úr Turbo Vision með merkimiða á efstu línunni. Hann tekur aldrei lyklaborðið; það gera
stýringarnar inni í honum.

![Flokkunarrammi með titlinum Options utan um tvo gátreiti](../../en/widgets/shots/group-box.svg)

## Í ívafi

Börnin eru staðsett í eigin hnitum rammans; ramminn tekur ystu röðina og ysta dálkinn á hverri hlið, svo að fyrsti
lausi reiturinn er `x: 1`, `y: 1`.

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

## Í Python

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

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `title` | `""` | Yfirskriftin á efri brúninni, tvo reiti inn, með bili hvorum megin; `~A~` runa er teiknuð í lit flýtilykla. Tóm: engin yfirskrift. |

| Stíleiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `border` | `single` | Stafir rammans: einn af rammastafatöflunum (`single`, `double`...). |

Hlutar hans eru `title` og `shortcut`, svo að stílblað geti litað yfirskriftina og merkta stafinn í henni.

## Sjá einnig

- [`GroupBox` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stílblöð](../06-stylesheets.md)
