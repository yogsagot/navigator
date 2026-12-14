<!-- source: ab11515117ab -->
# CheckBoxes

Een kolom onafhankelijke aan/uit-vakjes: `TCheckBoxes` van Turbo Vision. De `value` ervan is één getal, een bit per item, zodat drie vakjes waarvan het eerste en het laatste zijn aangevinkt `0b101` opleveren. Een [Cluster](cluster.md), net als [RadioButtons](radio-buttons.md).

![Drie selectievakjes in een dialoogvenster, het eerste en het laatste aangevinkt, het middelste gemengd](../../en/widgets/shots/check-boxes.svg)

## In opmaak

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Stel de vinkjes vanuit Python in, als getal: `dialog.options.value = 0b101`.

## In Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Lees het terug per bit of per opschrift:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` toont een vakje als `[?]`, aan noch uit: één dialoogvenster over meerdere dingen die van elkaar verschillen. Zo'n bit staat uit in `value`. Een druk zet het aan; een bit in `tristate` kan daarna weer op `[?]` terugkomen.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `items` | `[]` | De opschriften, elk met een optionele `~A~`-letter. |
| `value` | `0` | De aangevinkte vakjes, bit *i* voor item *i*. |
| `mixed` | `0` | De vakjes die als `[?]` worden getoond. |
| `tristate` | `0` | De vakjes die een druk weer op `[?]` mag zetten. |
| `sel` | `0` | Het item waarop het toetsenbord staat; het verplaatsen ervan vinkt niets aan. |
| `enable_mask` | `-1` | De items die gewijzigd kunnen worden, een bit elk; een gewist bit maakt het item grijs. |
| `tooltips` | `[]` | De tooltip van elk item, gelijklopend met `items`. |
| `checked` | | De aangevinkte opschriften zonder hun `~`-tekens (alleen lezen). |

Meer rijen dan `height` bevat lopen door in een volgende kolom. De markeringen volgen `--marks` van de applicatie (`[X]`, `[■]`...), of de stijleigenschap `look`.

## Toetsen

| Toets | Wat het doet |
|---|---|
| Up, Down, Home, End | Gaat tussen de items |
| Left, Right | Naar de volgende kolom, als er meerdere zijn |
| Space | Vinkt het item aan of uit |
| Alt+letter, letter | Vinkt het item aan of uit waarvan het opschrift die letter markeert |

Een klik vinkt het item onder de muisaanwijzer aan of uit.

## Zie ook

- [`CheckBoxes` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
