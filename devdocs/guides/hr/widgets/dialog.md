<!-- source: 1cf80c3f3072 -->
# Dialog

Uokviren, centriran, modalni okvir s retkom gumba i odgovorom: Turbo Visionov `TDialog`. Svaka druga kontrola u ovoj izložbi obično živi u jednome od njih. Dijaloški okvir je [Modal](modal.md) s gumbima.

![Dijaloški okvir koji pita treba li obrisati datoteku, s gumbima Yes i No](../../en/widgets/shots/dialog.svg)

## U označavanju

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

## U Pythonu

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

## Pokretanje i čitanje odgovora

`execute(app)` prikazuje dijaloški okvir i odgovara kad se zatvori. Rukovatelj ga nikad ne čeka: pokreće zadatak koji to čini, inače petlja okvira zastaje u potpunom zastoju (deadlock).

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

Što odgovara ovisi o retku gumba; OK odgovara onime što vrati `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `title` | `""` | Natpis na gornjem rubu. |
| `buttons` | `"ok-cancel"` | Redak gumba: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` ili `none`. |
| `prompt` | `""` | Redak teksta iznad gumba. |
| `modal_width`, `modal_height` | `50`, `10` | Veličina koju traži; centriran je. |
| `first_focus` | `None` | Kontrola do koje tipkovnica dolazi najprije. |
| `help_topic` | `""` | Što F1 prikazuje dok je tipkovnica ovdje. |
| `closable` | `True` | Iscrtava li se kut `[■]` i zatvara li ga. |
| `close_on_outside_click` | `False` | Otkazuje li ga klik izvan njega, kao Esc. |
| `buttons_row` | vlastiti | Vlastiti gumbi dijaloškog okvira, posljednji u redoslijedu tabulatora; navedite svoje uz `buttons: "none"`. |

| Odgovor | Redak |
|---|---|
| `accept()` / `None` | OK / Cancel ili Esc |
| `True` / `False` / `None` | Yes / No / Cancel ili Esc |

## Tipke

| Tipka | Što radi |
|---|---|
| Tab, Shift+Tab | Sljedeća ili prethodna kontrola; gumbi dijaloškog okvira dolaze posljednji |
| Alt+slovo | Kontrola čiji natpis označava to slovo znakom `~` |
| Enter | Zadani gumb (OK, Yes) |
| Esc | Odustajanje: dijaloški okvir odgovara s `None` |

## Vidi također

- [`Dialog` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
