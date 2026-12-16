<!-- source: 1cf80c3f3072 -->
# Dialog

Një kuti modale me kornizë, në qendër, me një rresht butonash dhe një përgjigje: `TDialog` i Turbo Vision. Çdo kontroll
tjetër i kësaj vitrine zakonisht jeton brenda një të tillë. Një kuti dialogu është një [Modal](modal.md) me butona.

![Një kuti dialogu që pyet nëse të fshihet një skedar, me Yes dhe No](../../en/widgets/shots/dialog.svg)

## Në shënjim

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

## Në Python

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

## Ekzekutimi dhe leximi i përgjigjes

`execute(app)` e shfaq kutinë e dialogut dhe përgjigjet kur ajo mbyllet. Një trajtues nuk e pret kurrë me `await`:
nis një detyrë që e pret, përndryshe cikli i kuadrove bllokohet përgjithmonë (deadlock).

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

Çfarë përgjigjet varet nga rreshti i butonave; OK përgjigjet me atë që kthen `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `title` | `""` | Titulli në skajin e sipërm. |
| `buttons` | `"ok-cancel"` | Rreshti: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` ose `none`. |
| `prompt` | `""` | Një rresht teksti mbi butonat. |
| `modal_width`, `modal_height` | `50`, `10` | Madhësia që kërkon; vendoset në qendër. |
| `first_focus` | `None` | Kontrolli ku shkon i pari tastiera. |
| `help_topic` | `""` | Çfarë shfaq F1 ndërkohë që tastiera është këtu brenda. |
| `closable` | `True` | Nëse këndi `[■]` vizatohet dhe e mbyll. |
| `close_on_outside_click` | `False` | Nëse një klikim jashtë e anulon, si Esc. |
| `buttons_row` | të vetat | Butonat e vetë kutisë së dialogut, të fundit në radhën e Tab-it; renditni tuajt me `buttons: "none"`. |

| Përgjigjja | Rreshti |
|---|---|
| `accept()` / `None` | OK / Anulo ose Esc |
| `True` / `False` / `None` | Po / Jo / Anulo ose Esc |

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Tab, Shift+Tab | Kontrolli pasues ose i mëparshëm; butonat e kutisë së dialogut vijnë të fundit |
| Alt+shkronja | Kontrolli, titulli i të cilit e shënon atë shkronjë me `~` |
| Enter | Butoni i parazgjedhur (OK, Po) |
| Esc | Anulo: kutia e dialogut përgjigjet `None` |

## Shihni edhe

- [`Dialog` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
