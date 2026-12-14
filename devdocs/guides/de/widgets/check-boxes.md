<!-- source: ab11515117ab -->
# CheckBoxes

Eine Spalte voneinander unabhängiger Kästchen zum Ein- und Ausschalten: Turbo Visions `TCheckBoxes`. Sein `value` ist
eine einzige Zahl mit einem Bit je Eintrag, sodass drei Kästchen, von denen das erste und das letzte angekreuzt sind,
`0b101` ergeben. Ein [Cluster](cluster.md), wie auch [RadioButtons](radio-buttons.md).

![Drei Kontrollkästchen in einem Dialog, das erste und das letzte angekreuzt, das mittlere gemischt](../../en/widgets/shots/check-boxes.svg)

## In Markup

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

Die Häkchen setzen Sie aus Python als Zahl: `dialog.options.value = 0b101`.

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

Zurücklesen lässt es sich nach Bit oder nach Beschriftung:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` zeigt ein Kästchen als `[?]`, weder ein noch aus: ein Dialog über mehrere Dinge, die sich nicht einig sind.
Ein solches Bit ist in `value` aus. Ein Druck schaltet es ein; ein Bit in `tristate` kann wieder zu `[?]`
zurückkehren.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `items` | `[]` | Die Beschriftungen, jede mit einem optionalen `~A~`-Buchstaben. |
| `value` | `0` | Die angekreuzten Kästchen, Bit *i* für Eintrag *i*. |
| `mixed` | `0` | Die als `[?]` gezeigten Kästchen. |
| `tristate` | `0` | Die Kästchen, die ein Druck wieder zu `[?]` machen darf. |
| `sel` | `0` | Der Eintrag, auf dem die Tastatur steht; ihn zu bewegen kreuzt nichts an. |
| `enable_mask` | `-1` | Die Einträge, die sich ändern lassen, ein Bit je Eintrag; ein gelöschtes Bit graut den Eintrag aus. |
| `tooltips` | `[]` | Der Tooltip jedes Eintrags, parallel zu `items`. |
| `checked` | | Die angekreuzten Beschriftungen ohne ihre `~`-Markierungen (nur lesbar). |

Mehr Zeilen, als `height` fasst, werden in einer weiteren Spalte fortgesetzt. Die Markierungen folgen der Option
`--marks` der Anwendung (`[X]`, `[■]`...) oder der Stileigenschaft `look`.

## Tasten

| Taste | Wirkung |
|---|---|
| Up, Down, Home, End | Zwischen den Einträgen wechseln |
| Left, Right | Die nächste Spalte, wenn es mehrere gibt |
| Space | Den Eintrag ankreuzen oder das Häkchen entfernen |
| Alt+Buchstabe, Buchstabe | Den Eintrag ankreuzen oder das Häkchen entfernen, dessen Beschriftung diesen Buchstaben markiert |

Ein Klick kreuzt den Eintrag unter dem Mauszeiger an.

## Siehe auch

- [`CheckBoxes` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
