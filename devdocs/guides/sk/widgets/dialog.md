<!-- source: 1cf80c3f3072 -->
# Dialog

Orámované, vycentrované, modálne okno s radom tlačidiel a odpoveďou: `TDialog` z Turbo Vision. Každý iný ovládací
prvok v tejto prehliadke zvyčajne býva v ňom. Dialógové okno je [Modal](modal.md) s tlačidlami.

![Dialógové okno, ktoré sa pýta, či zmazať súbor, s tlačidlami Yes a No](../../en/widgets/shots/dialog.svg)

## V značkovaní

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

## V Pythone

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

## Spustenie a prečítanie odpovede

`execute(app)` zobrazí dialógové okno a odpovie, keď sa zatvorí. Obsluha naň nikdy nečaká (`await`): spustí úlohu,
ktorá naň čaká, inak sa slučka snímok zablokuje (deadlock).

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

Čo odpovie, závisí od radu tlačidiel; OK odpovie tým, čo vráti `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `title` | `""` | Titulok na hornom okraji. |
| `buttons` | `"ok-cancel"` | Rad tlačidiel: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` alebo `none`. |
| `prompt` | `""` | Riadok textu nad tlačidlami. |
| `modal_width`, `modal_height` | `50`, `10` | Veľkosť, o ktorú žiada; je vycentrované. |
| `first_focus` | `None` | Ovládací prvok, ku ktorému príde klávesnica najprv. |
| `help_topic` | `""` | Čo ukáže F1, kým je klávesnica tu. |
| `closable` | `True` | Či sa vykreslí roh `[■]` a či ho zatvára. |
| `close_on_outside_click` | `False` | Či ho kliknutie mimo zruší, ako Esc. |
| `buttons_row` | vlastné | Vlastné tlačidlá dialógového okna, posledné v poradí prechodu klávesom Tab; s `buttons: "none"` vypíšte vlastné. |

| Odpoveď | Riadok |
|---|---|
| `accept()` / `None` | OK / Cancel alebo Esc |
| `True` / `False` / `None` | Yes / No / Cancel alebo Esc |

## Klávesy

| Kláves | Čo robí |
|---|---|
| Tab, Shift+Tab | Nasledujúci alebo predchádzajúci ovládací prvok; tlačidlá dialógového okna sú posledné |
| Alt+písmeno | Ovládací prvok, ktorého popis označuje to písmeno pomocou `~` |
| Enter | Predvolené tlačidlo (OK, Yes) |
| Esc | Zrušiť: dialógové okno odpovie `None` |

## Pozri tiež

- [`Dialog` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
