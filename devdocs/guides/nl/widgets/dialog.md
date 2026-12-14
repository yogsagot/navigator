<!-- source: 1cf80c3f3072 -->
# Dialog

Een omkaderd, gecentreerd, modaal venster met een rij knoppen en een antwoord: de `TDialog` van Turbo Vision. Elk ander
besturingselement in deze showroom staat meestal in een dialoogvenster. Een dialoogvenster is een [Modal](modal.md)
met knoppen.

![Een dialoogvenster dat vraagt of een bestand gewist moet worden, met Yes en No](../../en/widgets/shots/dialog.svg)

## In opmaak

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

## Uitvoeren en het antwoord lezen

`execute(app)` toont het dialoogvenster en antwoordt wanneer het sluit. Een handler wacht er nooit op met await: hij
start een taak die dat doet, anders loopt de frameloop vast.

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

Wat het antwoordt, hangt af van de knoppenrij; OK antwoordt wat `accept()` teruggeeft:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `title` | `""` | Het opschrift op de bovenrand. |
| `buttons` | `"ok-cancel"` | De rij: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` of `none`. |
| `prompt` | `""` | Een regel tekst boven de knoppen. |
| `modal_width`, `modal_height` | `50`, `10` | De grootte die het vraagt; het wordt gecentreerd. |
| `first_focus` | `None` | Het besturingselement waar het toetsenbord eerst naartoe gaat. |
| `help_topic` | `""` | Wat F1 toont zolang het toetsenbord hierin is. |
| `closable` | `True` | Of de hoek `[■]` getekend wordt en het venster sluit. |
| `close_on_outside_click` | `False` | Of een klik erbuiten het annuleert, zoals Esc doet. |
| `buttons_row` | de eigen | De eigen knoppen van het dialoogvenster, als laatste in de tabvolgorde; som uw eigen op met `buttons: "none"`. |

| Antwoord | Rij |
|---|---|
| `accept()` / `None` | OK / Cancel of Esc |
| `True` / `False` / `None` | Yes / No / Cancel of Esc |

## Toetsen

| Toets | Wat het doet |
|---|---|
| Tab, Shift+Tab | Het volgende of vorige besturingselement; de knoppen van het dialoogvenster komen als laatste |
| Alt+letter | Het besturingselement waarvan het opschrift die letter met `~` markeert |
| Enter | De standaardknop (OK, Yes) |
| Esc | Annuleren: het dialoogvenster antwoordt `None` |

## Zie ook

- [`Dialog` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
