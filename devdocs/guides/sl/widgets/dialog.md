<!-- source: 1cf80c3f3072 -->
# Dialog

Modalno okno z okvirjem na sredini zaslona, z vrsto gumbov in odgovorom: `TDialog` iz Turbo Visiona. Vsi drugi
kontrolniki v tej razstavi gradnikov navadno živijo v enem od njih. Pogovorno okno je [Modal](modal.md) z gumbi.

![Pogovorno okno, ki vpraša, ali naj izbriše datoteko, z gumboma Yes in No](../../en/widgets/shots/dialog.svg)

## V oznakah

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

## V Pythonu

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

## Zagon in branje odgovora

`execute(app)` prikaže pogovorno okno in odgovori, ko se zapre. Obravnavalnik ga nikoli ne čaka z `await`: zažene
opravilo, ki ga čaka, sicer se zanka sličic zaklene.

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

Kaj odgovori, je odvisno od vrste gumbov; OK odgovori s tem, kar vrne `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `title` | `""` | Naslov na zgornjem robu. |
| `buttons` | `"ok-cancel"` | Vrsta: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` ali `none`. |
| `prompt` | `""` | Vrstica besedila nad gumbi. |
| `modal_width`, `modal_height` | `50`, `10` | Velikost, ki jo zahteva; postavljeno je na sredino. |
| `first_focus` | `None` | Kontrolnik, h kateremu gre tipkovnica najprej. |
| `help_topic` | `""` | Kaj prikaže F1, dokler je tipkovnica tukaj. |
| `closable` | `True` | Ali je kot `[■]` izrisan in ga zapre. |
| `close_on_outside_click` | `False` | Ali ga klik zunaj prekliče, kot to stori Esc. |
| `buttons_row` | lastna | Lastni gumbi pogovornega okna, zadnji v zaporedju tipke Tab; svoje navedite z `buttons: "none"`. |

| Odgovor | Vrsta |
|---|---|
| `accept()` / `None` | OK / Cancel ali Esc |
| `True` / `False` / `None` | Yes / No / Cancel ali Esc |

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Tab, Shift+Tab | Naslednji ali prejšnji kontrolnik; gumbi pogovornega okna so zadnji |
| Alt+črka | Kontrolnik, katerega napis to črko označi z `~` |
| Enter | Privzeti gumb (OK, Yes) |
| Esc | Preklic: pogovorno okno odgovori z `None` |

## Glejte tudi

- [`Dialog` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
