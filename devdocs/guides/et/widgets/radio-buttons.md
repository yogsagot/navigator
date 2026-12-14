<!-- source: 6d035ea79436 -->
# RadioButtons

Valikute veerg, millest on valitud täpselt üks: Turbo Visioni `TRadioButtons`. Selle `value` on valitud elemendi
indeks. [Cluster](cluster.md), nagu ka [CheckBoxes](check-boxes.md).

![Kolm raadionuppu dialoogiaknas, teine valitud](../../en/widgets/shots/radio-buttons.svg)

## Märgistuses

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

## Pythonis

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

Lugege vastust indeksina või selle pealdisena:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `items` | `[]` | Pealdised, igaühel valikuline täht `~A~`. |
| `value` | `0` | Valitud elemendi indeks. |
| `sel` | `0` | Element, millel klaviatuur on; siin valib selle liigutamine ka elemendi. |
| `enable_mask` | `-1` | Valitavad elemendid, igaühele üks bitt; nullitud bitt muudab elemendi halliks. |
| `tooltips` | `[]` | Iga elemendi vihje (tooltip), omadusega `items` samas järjekorras. |
| `choice` | | Valitud pealdis ilma märgita `~` (ainult lugemiseks). |

Read, mis omaduse `height` sisse ei mahu, jätkuvad järgmises veerus.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Up, Down, Home, End | Liigub ja valib elemendi, kuhu liigutakse |
| Left, Right | Järgmine veerg, kui neid on mitu |
| Space | Valib elemendi |
| Alt+täht, täht | Valib elemendi, mille pealdis selle tähe märgib |

Klõps valib elemendi hiirekursori all.

## Vaata ka

- [`RadioButtons` teegi teatmikus](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
