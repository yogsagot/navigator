<!-- source: a743ccc0260b -->
# Modal

Ein fester, zentrierter, gerahmter Kasten, der alle Eingaben festhält, bis er schließt: Rahmen, Titel und
Schließsymbol, die jeder [Dialog](dialog.md) hat, ohne die Schaltflächen und die Antwort. Verwenden Sie ihn für einen
Kasten, der etwas zeigt und vom Code abgebaut wird, etwa ein „Bitte warten“; verwenden Sie einen `Dialog` für alles,
was fragt.

![Ein modaler Kasten, der meldet, dass er ein Verzeichnis liest](../../en/widgets/shots/modal.svg)

## In Markup

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Die Größe ist an `modal_width` und `modal_height` gebunden, und der Kasten ist zentriert: Setzen Sie diese, nie
`width` und `height`, sonst wird der Kasten beim Anzeigen auf den ganzen Bildschirm gestreckt.

## In Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Ein Modal hat kein `execute()`: Bringen Sie es mit `overlay()` der Anwendung auf den Bildschirm und nehmen Sie es mit
`close()` wieder weg. Tasten und Klicks außerhalb erreichen nichts, solange es angezeigt wird, und der Fokus kehrt
beim Schließen dorthin zurück, wo er war.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `title` | `""` | Zentriert auf der oberen Kante, mit einem Leerzeichen auf jeder Seite. |
| `modal_width`, `modal_height` | `50`, `10` | Die Größe, die er verlangt; er wird zentriert. |
| `closable` | `True` | Ob die Ecke `[■]` gezeichnet wird und ein Klick darauf den Kasten schließt. |
| `first_focus` | `None` | Das Steuerelement, zu dem die Tastatur zuerst geht, oder das erste in der Tab-Reihenfolge. |
| `help_topic` | `""` | Was F1 zeigt, solange die Tastatur hier ist. |

Stileigenschaften: `border` (standardmäßig `double`) und die Teile `::title` und `::icon`. Ein Modal wirft einen
Schatten.

## Tasten

| Taste | Wirkung |
|---|---|
| Alt+Buchstabe | Aktiviert das Steuerelement, dessen Beschriftung diesen Buchstaben mit `~` markiert |

Tab und Esc gehören einem [Dialog](dialog.md); ein bloßes Modal überlässt sie seinen Steuerelementen.

## Siehe auch

- [`Modal` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
