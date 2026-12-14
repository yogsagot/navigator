<!-- source: ab11515117ab -->
# CheckBoxes

En kolonne uavhengige av/på-bokser: Turbo Visions `TCheckBoxes`. `value` er ett tall, en bit per element, så tre
bokser der den første og den siste er avkrysset, leses som `0b101`. En [Cluster](cluster.md), slik
[RadioButtons](radio-buttons.md) også er.

![Tre avmerkingsbokser i en dialogboks, den første og den siste avkrysset, den midterste blandet](../../en/widgets/shots/check-boxes.svg)

## I markering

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

Sett avkrysningene fra Python, som et tall: `dialog.options.value = 0b101`.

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

Les den tilbake bit for bit eller etter tekst:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` viser en boks som `[?]`, verken på eller av: én dialogboks over flere ting som er uenige. En slik bit er av i
`value`. Et trykk setter den på; en bit i `tristate` kan komme tilbake til `[?]` igjen.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `items` | `[]` | Tekstene, hver med en valgfri `~A~`-bokstav. |
| `value` | `0` | De avkryssede boksene, bit *i* for element *i*. |
| `mixed` | `0` | Boksene som vises som `[?]`. |
| `tristate` | `0` | Boksene et trykk kan bringe tilbake til `[?]`. |
| `sel` | `0` | Elementet tastaturet står på; å flytte det krysser ikke av noe. |
| `enable_mask` | `-1` | Elementene som kan endres, en bit hver; en nullstilt bit gjør elementet grått. |
| `tooltips` | `[]` | Hvert elements verktøytips, i takt med `items`. |
| `checked` | | De avkryssede tekstene uten `~`-merkene (bare lesbar). |

Flere rader enn `height` rommer, fortsetter i en ny kolonne. Merkene følger programmets `--marks` (`[X]`,
`[■]`...), eller stilegenskapen `look`.

## Taster

| Tast | Hva den gjør |
|---|---|
| Up, Down, Home, End | Flytter mellom elementene |
| Left, Right | Neste kolonne, når det er flere |
| Space | Krysser av eller fjerner avkrysningen for elementet |
| Alt+bokstav, bokstav | Krysser av eller fjerner avkrysningen for elementet hvis tekst merker bokstaven |

Et klikk krysser av elementet under pekeren.

## Se også

- [`CheckBoxes` i bibliotekreferansen](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
