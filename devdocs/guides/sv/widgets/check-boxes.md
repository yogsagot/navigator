<!-- source: ab11515117ab -->
# CheckBoxes

En kolumn av oberoende rutor som är på eller av: Turbo Visions `TCheckBoxes`. Dess `value` är ett enda tal, en bit
per post, så tre rutor där den första och den sista är kryssade läses som `0b101`. En [Cluster](cluster.md), som
[RadioButtons](radio-buttons.md) är.

![Tre kryssrutor i en dialogruta, den första och den sista kryssade, den mittersta blandad](../../en/widgets/shots/check-boxes.svg)

## I märkspråket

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

Ge kryssen ett startvärde från Python, som ett tal: `dialog.options.value = 0b101`.

## I Python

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

Läs tillbaka dem bit för bit eller efter rubrik:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` visar en ruta som `[?]`, varken på eller av: en enda dialogruta över flera saker som inte stämmer överens.
En sådan bit är av i `value`. Ett tryck sätter den till på; en bit i `tristate` kan komma tillbaka till `[?]` igen.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `items` | `[]` | Rubrikerna, var och en med en valfri `~A~`-bokstav. |
| `value` | `0` | De kryssade rutorna, bit *i* för post *i*. |
| `mixed` | `0` | Rutorna som visas som `[?]`. |
| `tristate` | `0` | Rutorna som ett tryck kan föra tillbaka till `[?]`. |
| `sel` | `0` | Posten som tangentbordet står på; att flytta den kryssar ingenting. |
| `enable_mask` | `-1` | Posterna som går att ändra, en bit var; en nollställd bit gråar ut posten. |
| `tooltips` | `[]` | Varje posts verktygstips, i takt med `items`. |
| `checked` | | De kryssade rubrikerna utan sina `~`-markeringar (skrivskyddad). |

Fler rader än `height` rymmer fortsätter i en ny kolumn. Markeringarna följer programmets `--marks` (`[X]`,
`[■]`...) eller stilegenskapen `look`.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Up, Down, Home, End | Flyttar mellan posterna |
| Left, Right | Nästa kolumn, när det finns flera |
| Space | Kryssar i eller ur posten |
| Alt+bokstav, bokstav | Kryssar i eller ur den post vars rubrik markerar bokstaven |

Ett klick kryssar posten under pekaren.

## Se även

- [`CheckBoxes` i biblioteksreferensen](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
