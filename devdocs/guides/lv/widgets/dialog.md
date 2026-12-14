<!-- source: 1cf80c3f3072 -->
# Dialog

Ierāmēts, centrēts, modāls lodziņš ar pogu rindu un atbildi: Turbo Vision `TDialog`. Katra cita šīs vitrīnas vadīkla
parasti dzīvo kādā no tiem. Dialogs ir [Modal](modal.md) ar pogām.

![Dialogs, kas jautā, vai dzēst failu, ar pogām Jā un Nē](../../en/widgets/shots/dialog.svg)

## Iezīmēšanā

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

## Python kodā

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

## Palaišana un atbildes nolasīšana

`execute(app)` parāda dialogu un atbild, kad tas aizveras. Apstrādātājs to nekad negaida ar await: tas palaiž
uzdevumu, kas to dara, citādi kadru cikls nonāk strupceļā.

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

Ko tas atbild, ir atkarīgs no pogu rindas; OK atbild to, ko atgriež `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `title` | `""` | Paraksts uz augšējās malas. |
| `buttons` | `"ok-cancel"` | Rinda: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` vai `none`. |
| `prompt` | `""` | Teksta rinda virs pogām. |
| `modal_width`, `modal_height` | `50`, `10` | Izmērs, ko tas prasa; tas tiek centrēts. |
| `first_focus` | `None` | Vadīkla, uz kuru tastatūra pāriet vispirms. |
| `help_topic` | `""` | Ko F1 rāda, kamēr tastatūra ir šeit. |
| `closable` | `True` | Vai stūris `[■]` tiek zīmēts un to aizver. |
| `close_on_outside_click` | `False` | Vai klikšķis ārpus tā to atceļ, kā to dara Esc. |
| `buttons_row` | savs | Dialoga paša pogas, tabulēšanas secībā pēdējās; savas uzskaitiet ar `buttons: "none"`. |

| Atbilde | Rinda |
|---|---|
| `accept()` / `None` | OK / Atcelt vai Esc |
| `True` / `False` / `None` | Jā / Nē / Atcelt vai Esc |

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Tab, Shift+Tab | Nākamā vai iepriekšējā vadīkla; dialoga pogas nāk pēdējās |
| Alt+burts | Vadīkla, kuras parakstā šis burts atzīmēts ar `~` |
| Enter | Noklusējuma poga (OK, Jā) |
| Esc | Atcelt: dialogs atbild `None` |

## Skatīt arī

- [`Dialog` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
