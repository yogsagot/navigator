<!-- source: 1cf80c3f3072 -->
# Dialog

En modal boks med ramme, sentrert, med en rad knapper og et svar: Turbo Visions `TDialog`. Alle de andre kontrollene
i denne widgetutstillingen bor vanligvis i en slik. En dialogboks er en [Modal](modal.md) med knapper.

![En dialogboks som spør om en fil skal slettes, med Yes og No](../../en/widgets/shots/dialog.svg)

## I markering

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

## Kjøre den og lese svaret

`execute(app)` viser dialogboksen og svarer når den lukkes. En behandler venter aldri på den med await: den starter en
oppgave som gjør det, ellers låser bildeløkken seg.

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

Hva den svarer avhenger av knapperaden; OK svarer det `accept()` returnerer:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `title` | `""` | Teksten på øvre kant. |
| `buttons` | `"ok-cancel"` | Raden: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` eller `none`. |
| `prompt` | `""` | En tekstlinje over knappene. |
| `modal_width`, `modal_height` | `50`, `10` | Størrelsen den ber om; den sentreres. |
| `first_focus` | `None` | Kontrollen tastaturet går til først. |
| `help_topic` | `""` | Det F1 viser mens tastaturet er her inne. |
| `closable` | `True` | Om hjørnet `[■]` tegnes og lukker den. |
| `close_on_outside_click` | `False` | Om et klikk utenfor avbryter den, slik Esc gjør. |
| `buttons_row` | sin egen | Dialogboksens egne knapper, sist i tabulatorrekkefølgen; list opp dine egne med `buttons: "none"`. |

| Svar | Rad |
|---|---|
| `accept()` / `None` | OK / Cancel eller Esc |
| `True` / `False` / `None` | Yes / No / Cancel eller Esc |

## Taster

| Tast | Hva den gjør |
|---|---|
| Tab, Shift+Tab | Neste eller forrige kontroll; dialogboksens knapper kommer sist |
| Alt+bokstav | Kontrollen der teksten markerer den bokstaven med `~` |
| Enter | Standardknappen (OK, Yes) |
| Esc | Avbryt: dialogboksen svarer `None` |

## Se også

- [`Dialog` i bibliotekreferansen](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
