<!-- source: ab11515117ab -->
# CheckBoxes

Sloupec nezávislých zaškrtávacích polí: `TCheckBoxes` z Turbo Vision. Jeho `value` je jediné číslo, jeden bit na
položku, takže tři pole se zaškrtnutým prvním a posledním dávají `0b101`. Je to [Cluster](cluster.md), stejně jako
[RadioButtons](radio-buttons.md).

![Tři zaškrtávací pole v dialogovém okně, první a poslední zaškrtnuté, prostřední ve smíšeném stavu](../../en/widgets/shots/check-boxes.svg)

## Ve značkování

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

Zaškrtnutí nastavte z Pythonu jako číslo: `dialog.options.value = 0b101`.

## V Pythonu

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

Zpět je přečtete po bitech nebo podle popisku:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` ukazuje pole jako `[?]`, ani zapnuté, ani vypnuté: jedno dialogové okno nad několika věcmi, které se
neshodují. Takový bit je ve `value` vypnutý. Stisk ho přepne na zapnutý; bit v `tristate` se může do `[?]` zase
vrátit.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `items` | `[]` | Popisky, každý s volitelným písmenem `~A~`. |
| `value` | `0` | Zaškrtnutá pole, bit *i* pro položku *i*. |
| `mixed` | `0` | Pole zobrazená jako `[?]`. |
| `tristate` | `0` | Pole, která stisk může vrátit do `[?]`. |
| `sel` | `0` | Položka, na které je klávesnice; jejím posunem se nic nezaškrtne. |
| `enable_mask` | `-1` | Položky, které lze měnit, po bitu; vynulovaný bit položku zašedí. |
| `tooltips` | `[]` | Tip (tooltip) každé položky, souběžně s `items`. |
| `checked` | | Zaškrtnuté popisky bez značek `~` (jen ke čtení). |

Řádky, které se nevejdou do `height`, pokračují v dalším sloupci. Značky se řídí volbou aplikace `--marks` (`[X]`,
`[■]`...) nebo vlastností stylu `look`.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Up, Down, Home, End | Pohyb mezi položkami |
| Left, Right | Další sloupec, je-li jich více |
| Space | Zaškrtne položku nebo zaškrtnutí zruší |
| Alt+písmeno, písmeno | Zaškrtne nebo odškrtne položku, jejíž popisek je tím písmenem označen |

Kliknutí zaškrtne položku pod ukazatelem.

## Viz také

- [`CheckBoxes` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
