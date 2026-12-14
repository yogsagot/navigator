<!-- source: 6d035ea79436 -->
# RadioButtons

Sloupec voleb, z nichž je vybrána právě jedna: `TRadioButtons` z Turbo Vision. Jeho `value` je index vybrané volby.
[Cluster](cluster.md), stejně jako [CheckBoxes](check-boxes.md).

![Tři přepínače v dialogovém okně, vybraný je druhý](../../en/widgets/shots/radio-buttons.svg)

## Ve značkování

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## V Pythonu

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Odpověď čtěte jako index nebo jako její popisek:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `items` | `[]` | Popisky, každý s volitelným písmenem `~A~`. |
| `value` | `0` | Index vybrané položky. |
| `sel` | `0` | Položka, na které je klávesnice; zde ji pohyb zároveň vybere. |
| `enable_mask` | `-1` | Položky, které lze vybrat, po jednom bitu; vynulovaný bit položku zašedí. |
| `tooltips` | `[]` | Tip (tooltip) každé položky, souběžně s `items`. |
| `choice` | | Vybraný popisek bez značky `~` (jen pro čtení). |

Řádky, které se nevejdou do `height`, pokračují v dalším sloupci.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Up, Down, Home, End | Pohyb a výběr položky, na kterou se přesunul |
| Left, Right | Další sloupec, když jich je víc |
| Space | Vybere položku |
| Alt+písmeno, písmeno | Vybere položku, jejíž popisek je označuje |

Kliknutí vybere položku pod ukazatelem.

## Viz také

- [`RadioButtons` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
