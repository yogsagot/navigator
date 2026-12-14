<!-- source: 1cf80c3f3072 -->
# Dialog

En ram som är centrerad och modal, med en rad knappar och ett svar: Turbo Visions `TDialog`. Alla andra kontroller i
den här utställningen bor oftast i en sådan. En dialogruta är en [Modal](modal.md) med knappar.

![En dialogruta som frågar om en fil ska raderas, med Yes och No](../../en/widgets/shots/dialog.svg)

## I märkspråket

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

## Köra den och läsa svaret

`execute(app)` visar dialogrutan och svarar när den stängs. En hanterare väntar aldrig på den med await: den startar
en uppgift som gör det, annars låser sig bildruteloopen.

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

Vad den svarar beror på knappraden; OK svarar med det som `accept()` returnerar:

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

| Egenskap | Standard | Vad det är |
|---|---|---|
| `title` | `""` | Titeln på den övre kanten. |
| `buttons` | `"ok-cancel"` | Raden: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` eller `none`. |
| `prompt` | `""` | En textrad ovanför knapparna. |
| `modal_width`, `modal_height` | `50`, `10` | Storleken den ber om; den centreras. |
| `first_focus` | `None` | Kontrollen som tangentbordet går till först. |
| `help_topic` | `""` | Vad F1 visar medan tangentbordet är här inne. |
| `closable` | `True` | Om hörnet `[■]` ritas och stänger den. |
| `close_on_outside_click` | `False` | Om ett klick utanför avbryter den, som Esc gör. |
| `buttons_row` | sin egen | Dialogrutans egna knappar, sist i tabbordningen; lista dina egna med `buttons: "none"`. |

| Svar | Rad |
|---|---|
| `accept()` / `None` | OK / Cancel eller Esc |
| `True` / `False` / `None` | Yes / No / Cancel eller Esc |

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Tab, Shift+Tab | Nästa eller föregående kontroll; dialogrutans knappar kommer sist |
| Alt+bokstav | Kontrollen vars rubrik markerar den bokstaven med `~` |
| Enter | Standardknappen (OK, Yes) |
| Esc | Avbryt: dialogrutan svarar `None` |

## Se även

- [`Dialog` i biblioteksreferensen](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
