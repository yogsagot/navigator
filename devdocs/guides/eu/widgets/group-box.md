<!-- source: 9e5d10a7bc22 -->
# GroupBox

Lotutako kontrolen inguruko marko bakun bat, izenburuduna, DOS Navigator-en *Sistema-informazioa* leihoak bere koadroak marrazten zituen bezala: Turbo Vision-en ikuspegi markoduna, goiko lerroan etiketa batekin. Ez du inoiz teklatua hartzen; barruko kontrolek hartzen dute.

![Options izenburua duen talde-koadroa, bi kontrol-lauki inguratzen dituena](../../en/widgets/shots/group-box.svg)

## Markaketan

Haurrak koadroaren beraren koordenatuetan kokatzen dira; markoak alde bakoitzeko kanpoko errenkada eta zutabea hartzen ditu, beraz lehen gelaxka librea `x: 1`, `y: 1` da.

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

## Pythonen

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

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `title` | `""` | Goiko ertzeko etiketa, bi gelaxka barrurago, alde bakoitzean zuriune bat duela; `~A~` zati bat lasterbidearen kolorean marrazten da. Hutsik: etiketarik ez. |

| Estilo-propietatea | Lehenetsia | Zer den |
|---|---|---|
| `border` | `single` | Markoaren karaktereak: koadro-karaktere multzoetako bat (`single`, `double`...). |

Haren zatiak `title` eta `shortcut` dira, estilo-orri batek etiketa eta haren letra markatua koloreztatu ditzan.

## Ikusi hauek ere

- [`GroupBox` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Estilo-orriak](../06-stylesheets.md)
