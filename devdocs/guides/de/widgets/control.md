<!-- source: bb334b16b18d -->
# Control

Die Basis von allem, dem ein Dialog die Tastatur geben kann: die fokussierbare View von Turbo Vision. Ein `Control` ist ein [Widget](widget.md), das den Fokus annimmt, sofern es nicht deaktiviert ist, auf seinen `~X~`-Buchstaben reagiert und seine deklarierten Eigenschaften als Konstruktor-Schlüsselwörter entgegennimmt. Leiten Sie davon ab, wenn Sie ein Steuerelement brauchen, das die Bibliothek nicht hat.

![Ein Dialog mit einem auf Control aufgebauten Mengenregler und einer OK-Schaltfläche](../../en/widgets/shots/control.svg)

## In Markup

Die Markup-Hälfte eines Steuerelements deklariert, was es enthält; wie es zeichnet und was Tasten bewirken, gehört der handgeschriebenen Hälfte (`stepper.py` neben `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

In einem Dialog verhält es sich wie jedes Steuerelement: `Stepper:` mit `text: "~Q~uantity"`, `value: 3`, und die Tab-Reihenfolge des Dialogs, sein Buchstabe und `disabled` funktionieren sofort.

## In Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` sorgt dafür, dass `Stepper(value=3)` funktioniert: Jeder reaktive Wert, den die Klasse deklariert, ist ein Schlüsselwort. Das erste Steuerelement des Dialogs bekommt die Tastatur, daher zeigt das Bild den Regler fokussiert.

Ein Stylesheet gestaltet es über seinen Klassennamen, seine Teile und Zustände (die eigenen Variablen des Themes halten es im Aussehen des Dialogs):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Was es zu Widget hinzufügt

| Name | Bedeutung |
|---|---|
| `accepts_focus` | Klassenattribut: ob es die Tastatur annähme, wenn es aktiviert ist. `False` bei einem [Label](label.md). |
| `disabled` | Nimmt es aus der Tab-Reihenfolge und graut es aus; `inert` ist wahr, solange es selbst oder ein Vorfahre deaktiviert ist. |
| `can_focus` | Gebunden an `accepts_focus and not inert`: lesen Sie es, weisen Sie ihm nichts zu. |
| `key` | Was es bearbeitet, als Name, für eine Seite, die ihre Steuerelemente darüber vorbelegt und einsammelt. |
| `shortcut` | Berechnet: der `~letter~` seines `text`, kleingeschrieben, oder `""`. |
| `shortcut_match(letter)` | Ob der Buchstabe es gerade erreicht. |
| `activate(letter)` | Was der Buchstabe bewirkt: den Fokus setzen, sofern eine Unterklasse nicht mehr festlegt (eine Schaltfläche wird gedrückt). |
| `on_mouse_click` | Setzt bei einem linken Klick den Fokus und beansprucht nichts: Rufen Sie es in einer Überschreibung zuerst auf. |

`parse_shortcut("~O~K")` ergibt `("OK", 0, "o")`; `shortcut_runs` und `draw_caption` zeichnen eine Beschriftung mit hervorgehobenem Buchstaben in einem Aufruf.

## Siehe auch

- [`Control` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), das Steuerelement hinter Kontrollkästchen und Optionsfeldern
- [Widget](widget.md) und [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
