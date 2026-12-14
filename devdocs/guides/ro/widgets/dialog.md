<!-- source: 1cf80c3f3072 -->
# Dialog

O casetă modală, încadrată și centrată, cu un rând de butoane și un răspuns: `TDialog` din Turbo Vision. Toate
celelalte controale din această galerie trăiesc de obicei într-una. O casetă de dialog este un [Modal](modal.md) cu
butoane.

![O casetă de dialog care întreabă dacă să șteargă un fișier, cu Yes și No](../../en/widgets/shots/dialog.svg)

## În marcaj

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

## În Python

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

## Rularea și citirea răspunsului

`execute(app)` afișează caseta de dialog și răspunde când aceasta se închide. Un handler nu o așteaptă niciodată
(await): pornește un task care o face, altfel bucla de cadre se blochează (deadlock).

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

Răspunsul depinde de rândul de butoane; OK răspunde cu ce întoarce `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `title` | `""` | Titlul de pe marginea de sus. |
| `buttons` | `"ok-cancel"` | Rândul: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` sau `none`. |
| `prompt` | `""` | O linie de text deasupra butoanelor. |
| `modal_width`, `modal_height` | `50`, `10` | Dimensiunea pe care o cere; este centrată. |
| `first_focus` | `None` | Controlul la care ajunge mai întâi tastatura. |
| `help_topic` | `""` | Ce afișează F1 cât timp tastatura este aici. |
| `closable` | `True` | Dacă colțul `[■]` este desenat și o închide. |
| `close_on_outside_click` | `False` | Dacă un clic în afara ei o anulează, ca Esc. |
| `buttons_row` | ale ei | Butoanele proprii ale casetei de dialog, ultimele în ordinea Tab; enumerați-le pe ale dumneavoastră cu `buttons: "none"`. |

| Răspuns | Rând |
|---|---|
| `accept()` / `None` | OK / Cancel sau Esc |
| `True` / `False` / `None` | Yes / No / Cancel sau Esc |

## Taste

| Tastă | Ce face |
|---|---|
| Tab, Shift+Tab | Controlul următor sau cel anterior; butoanele casetei de dialog vin ultimele |
| Alt+literă | Controlul al cărui titlu marchează acea literă cu `~` |
| Enter | Butonul implicit (OK, Yes) |
| Esc | Anulare: caseta de dialog răspunde `None` |

## Vedeți și

- [`Dialog` în referința bibliotecii](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
