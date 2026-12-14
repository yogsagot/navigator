<!-- source: 6d035ea79436 -->
# RadioButtons

Eine Spalte von Auswahlmöglichkeiten, von denen genau eine gewählt ist: `TRadioButtons` von Turbo Vision. Sein `value` ist der Index der gewählten. Ein [Cluster](cluster.md), wie [CheckBoxes](check-boxes.md).

![Drei Optionsfelder in einem Dialog, das zweite gewählt](../../en/widgets/shots/radio-buttons.svg)

## In Markup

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

## In Python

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

Lesen Sie die Antwort als Index oder als ihre Beschriftung:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `items` | `[]` | Die Beschriftungen, jede mit einem optionalen `~A~`-Buchstaben. |
| `value` | `0` | Der Index des gewählten Eintrags. |
| `sel` | `0` | Der Eintrag, auf dem die Tastatur steht; hier wählt ihn das Bewegen auch. |
| `enable_mask` | `-1` | Die wählbaren Einträge, ein Bit pro Eintrag; ein gelöschtes Bit graut den Eintrag aus. |
| `tooltips` | `[]` | Der Tooltip jedes Eintrags, parallel zu `items`. |
| `choice` | | Die gewählte Beschriftung, ohne ihre `~`-Markierung (nur lesbar). |

Mehr Zeilen, als `height` fasst, gehen in einer weiteren Spalte weiter.

## Tasten

| Taste | Wirkung |
|---|---|
| Up, Down, Home, End | Bewegen und den Eintrag wählen, zu dem bewegt wurde |
| Left, Right | Die nächste Spalte, wenn es mehrere gibt |
| Space | Den Eintrag wählen |
| Alt+Buchstabe, Buchstabe | Den Eintrag wählen, dessen Beschriftung ihn markiert |

Ein Klick wählt den Eintrag unter dem Mauszeiger.

## Siehe auch

- [`RadioButtons` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
