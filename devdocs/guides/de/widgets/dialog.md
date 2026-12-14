<!-- source: 1cf80c3f3072 -->
# Dialog

Ein gerahmter, zentrierter, modaler Kasten mit einer Reihe von Schaltflächen und einer Antwort: der `TDialog` von
Turbo Vision. Jedes andere Steuerelement dieser Vitrine lebt meist in einem. Ein Dialog ist ein [Modal](modal.md) mit
Schaltflächen.

![Ein Dialog, der fragt, ob eine Datei gelöscht werden soll, mit Yes und No](../../en/widgets/shots/dialog.svg)

## In Markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## In Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Ausführen und die Antwort lesen

`execute(app)` zeigt den Dialog an und antwortet, wenn er sich schließt. Ein Handler wartet nie darauf: Er startet
einen Task, der es tut, sonst blockiert sich die Frame-Schleife.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Was er antwortet, hängt von der Schaltflächenreihe ab; OK antwortet mit dem, was `accept()` zurückgibt:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `title` | `""` | Die Beschriftung am oberen Rand. |
| `buttons` | `"ok-cancel"` | Die Reihe: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` oder `none`. |
| `prompt` | `""` | Eine Textzeile über den Schaltflächen. |
| `modal_width`, `modal_height` | `50`, `10` | Die Größe, die er verlangt; er wird zentriert. |
| `first_focus` | `None` | Das Steuerelement, das die Tastatur zuerst erhält. |
| `help_topic` | `""` | Was F1 zeigt, solange die Tastatur hier ist. |
| `closable` | `True` | Ob die Ecke `[■]` gezeichnet wird und ihn schließt. |
| `close_on_outside_click` | `False` | Ob ein Klick außerhalb ihn abbricht, wie Esc. |
| `buttons_row` | seine eigene | Die eigenen Schaltflächen des Dialogs, zuletzt in der Tab-Reihenfolge; eigene listen Sie mit `buttons: "none"` auf. |

| Antwort | Reihe |
|---|---|
| `accept()` / `None` | OK / Abbrechen oder Esc |
| `True` / `False` / `None` | Ja / Nein / Abbrechen oder Esc |

## Tasten

| Taste | Wirkung |
|---|---|
| Tab, Shift+Tab | Das nächste oder vorige Steuerelement; die Schaltflächen des Dialogs kommen zuletzt |
| Alt+Buchstabe | Das Steuerelement, dessen Beschriftung diesen Buchstaben mit `~` markiert |
| Enter | Die Standardschaltfläche (OK, Ja) |
| Esc | Abbrechen: Der Dialog antwortet `None` |

## Siehe auch

- [`Dialog` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
