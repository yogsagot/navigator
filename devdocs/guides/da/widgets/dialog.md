<!-- source: 1cf80c3f3072 -->
# Dialog

En modal boks med ramme, centreret, med en række knapper og et svar: Turbo Visions `TDialog`. Alle de andre
kontrolelementer i dette showroom bor som regel i en. En dialogboks er en [Modal](modal.md) med knapper.

![En dialogboks, der spørger, om en fil skal slettes, med Yes og No](../../en/widgets/shots/dialog.svg)

## I markup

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

## I Python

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

## At køre den og læse svaret

`execute(app)` viser dialogboksen og svarer, når den lukkes. En handler venter aldrig på den med await: den starter
en opgave, der gør det, ellers går frame-løkken i baglås.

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

Hvad den svarer, afhænger af knaprækken; OK svarer det, som `accept()` returnerer:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `title` | `""` | Teksten på den øverste kant. |
| `buttons` | `"ok-cancel"` | Rækken: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` eller `none`. |
| `prompt` | `""` | En linje tekst over knapperne. |
| `modal_width`, `modal_height` | `50`, `10` | Den størrelse, den beder om; den centreres. |
| `first_focus` | `None` | Det kontrolelement, tastaturet går til først. |
| `help_topic` | `""` | Hvad F1 viser, mens tastaturet er herinde. |
| `closable` | `True` | Om hjørnet `[■]` tegnes og lukker den. |
| `close_on_outside_click` | `False` | Om et klik uden for den annullerer den, som Esc gør. |
| `buttons_row` | dens egen | Dialogboksens egne knapper, sidst i tab-rækkefølgen; angiv dine egne med `buttons: "none"`. |

| Svar | Række |
|---|---|
| `accept()` / `None` | OK / Cancel eller Esc |
| `True` / `False` / `None` | Yes / No / Cancel eller Esc |

## Taster

| Tast | Hvad den gør |
|---|---|
| Tab, Shift+Tab | Det næste eller forrige kontrolelement; dialogboksens knapper kommer sidst |
| Alt+bogstav | Det kontrolelement, hvis tekst markerer det bogstav med `~` |
| Enter | Standardknappen (OK, Yes) |
| Esc | Annuller: dialogboksen svarer `None` |

## Se også

- [`Dialog` i biblioteksreferencen](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
