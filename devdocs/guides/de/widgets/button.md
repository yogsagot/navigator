<!-- source: c05477d6bb32 -->
# Button

Ein Kasten zum Drücken mit zentrierter Beschriftung und einem Schatten aus Halbblöcken: Turbo Visions `TButton`, wie
DOS Navigator ihn zeichnet. `►` und `◄` markieren die Schaltfläche, die Enter drücken würde. Gedrückt fordert sie
ihren `command` an oder sendet einen Klick.

![Ein Dialog mit einer Schaltfläche Browse neben einem Feld, über OK und Cancel](../../en/widgets/shots/button.svg)

## In Markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Eine Schaltfläche ist zwei Zeilen hoch (ihre Fläche und ihr Schatten) und eine Spalte breiter als ihre Fläche.
`on_click:` ist ein einzeiliger Handler; ohne eine solche Zeile erreicht ein Klick auf ein Kind mit einer `id` die
Python-Hälfte als `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## In Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Eine Schaltfläche, die statt eines Klicks einen Befehl ausführt, bekommt ihn als `command=`: eine Befehlsklasse
oder -instanz, angefordert so, wie eine Taste oder ein Menüeintrag ihn anfordern würde.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `text` | `""` | Die Beschriftung, mit einem `~A~`-Abschnitt, der den Buchstaben markiert, der sie drückt. |
| `default` | `False` | Ob Enter diese Schaltfläche von überall im Dialog aus drückt. Eine pro Dialog. |
| `command` | `None` | Eine Befehlsklasse oder -instanz, die beim Drücken angefordert wird; `None` sendet stattdessen einen Klick. |
| `flat` | `False` | Ohne Schatten gezeichnet, die Fläche füllt das Rechteck: eine kleine einzeilige Schaltfläche neben einer Zeile. |
| `down` | `False` | Ob sie gedrückt gezeichnet wird: unter der Maus oder unter Space gehalten. |

## Ereignisse und Tasten

| Ereignis | Wann |
|---|---|
| `ClickEvent` (`on_click`) | Gedrückt mit Enter, Space, Alt und ihrem Buchstaben oder einem Klick, und sie hat keinen `command` |

| Taste | Wirkung |
|---|---|
| Enter, Space | Sie drücken; Space klickt beim Loslassen |
| Alt+Buchstabe | Die Tastatur übernehmen und drücken, von überall im Dialog |
| Left, Up, Right, Down | Die Tastatur zur benachbarten Schaltfläche der Reihe |

Ein Klick kommt, wenn die Maustaste über ihr losgelassen wird. Ihr Tooltip nennt die Tasten, die sie drücken.

## Siehe auch

- [`Button` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md), [Ereignisse, Befehle und Tasten](../05-events-commands-keys.md)
