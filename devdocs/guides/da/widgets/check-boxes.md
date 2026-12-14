<!-- source: ab11515117ab -->
# CheckBoxes

En kolonne af uafhængige tænd/sluk-felter: Turbo Visions `TCheckBoxes`. Dens `value` er ét tal med en bit pr.
element, så tre felter, hvor det første og det sidste er afkrydset, læses som `0b101`. En [Cluster](cluster.md),
ligesom [RadioButtons](radio-buttons.md).

![Tre afkrydsningsfelter i en dialogboks, det første og det sidste afkrydset, det midterste blandet](../../en/widgets/shots/check-boxes.svg)

## I markup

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

Sæt afkrydsningerne fra Python, som et tal: `dialog.options.value = 0b101`.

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

Læs dem igen pr. bit eller pr. tekst:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` viser et felt som `[?]`, hverken til eller fra: én dialogboks over flere ting, der ikke er enige. Sådan en bit
er slået fra i `value`. Et tryk slår den til; en bit i `tristate` kan komme tilbage til `[?]` igen.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `items` | `[]` | Teksterne, hver med et valgfrit `~A~`-bogstav. |
| `value` | `0` | De afkrydsede felter, bit *i* for element *i*. |
| `mixed` | `0` | Felterne, der vises som `[?]`. |
| `tristate` | `0` | Felterne, som et tryk kan bringe tilbage til `[?]`. |
| `sel` | `0` | Elementet, tastaturet står på; at flytte det afkrydser intet. |
| `enable_mask` | `-1` | Elementerne, der kan ændres, en bit hver; en slettet bit gør elementet gråt. |
| `tooltips` | `[]` | Hvert elements tooltip, i takt med `items`. |
| `checked` | | De afkrydsede tekster uden deres `~`-mærker (skrivebeskyttet). |

Flere rækker, end `height` kan rumme, fortsætter i en ny kolonne. Mærkerne følger programmets `--marks` (`[X]`,
`[■]`...) eller stilegenskaben `look`.

## Taster

| Tast | Hvad den gør |
|---|---|
| Up, Down, Home, End | Flyt mellem elementerne |
| Left, Right | Næste kolonne, når der er flere |
| Space | Sæt eller fjern krydset ved elementet |
| Alt+bogstav, bogstav | Sæt eller fjern krydset ved elementet, hvis tekst markerer det bogstav |

Et klik afkrydser elementet under musemarkøren.

## Se også

- [`CheckBoxes` i biblioteksreferencen](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
