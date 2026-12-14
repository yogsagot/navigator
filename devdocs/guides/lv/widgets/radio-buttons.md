<!-- source: 6d035ea79436 -->
# RadioButtons

Izvēļu kolonna, no kurām izvēlēta ir tieši viena: Turbo Vision `TRadioButtons`. Tās `value` ir izvēlētās izvēles
indekss. Tā ir [Cluster](cluster.md), tāpat kā [CheckBoxes](check-boxes.md).

![Trīs radiopogas dialogā, izvēlēta otrā](../../en/widgets/shots/radio-buttons.svg)

## Iezīmēšanā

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

## Python kodā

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

Nolasiet atbildi kā indeksu vai kā tā uzrakstu:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `items` | `[]` | Uzraksti, katrs ar neobligātu `~A~` burtu. |
| `value` | `0` | Izvēlētā elementa indekss. |
| `sel` | `0` | Elements, uz kura ir tastatūra; šeit, to pārvietojot, tiek izvēlēts arī elements. |
| `enable_mask` | `-1` | Elementi, ko var izvēlēties, pa bitam katram; notīrīts bits elementu padara pelēku. |
| `tooltips` | `[]` | Katra elementa rīka padoms, atbilstoši `items`. |
| `choice` | | Izvēlētais uzraksts bez `~` atzīmes (tikai lasāms). |

Rindas, kas neietilpst `height`, turpinās nākamajā kolonnā.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Up, Down, Home, End | Pārvietojas un izvēlas elementu, uz kuru pārvietojas |
| Left, Right | Nākamā kolonna, ja to ir vairākas |
| Space | Izvēlas elementu |
| Alt+burts, burts | Izvēlas elementu, kura uzrakstā šis burts ir atzīmēts |

Klikšķis izvēlas elementu zem rādītāja.

## Skatīt arī

- [`RadioButtons` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
