<!-- source: 1cf80c3f3072 -->
# Dialog

Rūmeits, centrā nūlykts, modals lūgs ar pogu rindu i atbiļdi: Turbo Vision `TDialog`. Kotra cyta itūs vitrinys
vadeikla parostai dzeivoj kaidā nu jim. Dialogs ir [Modal](modal.md) ar pogom.

![Dialogs, kas vaicoj, voi dzēst failu, ar pogom Yes i No](../../en/widgets/shots/dialog.svg)

## Īzeimēšonā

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

## Palaišona i atbiļdis nūlaseišona

`execute(app)` paruoda dialogu i atbiļd, kod tys aiztaisuos. Apstruoduotuojs jū nikod nagaida ar `await`: tys palaiž
uzdavumu, kas gaida, cytaiž kadru cikls īstreib strupceļā.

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

Kū jis atbiļd, ir atkareigs nu pogu rindys; OK atbiļd tū, kū atgrīž `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `title` | `""` | Paraksts iz viersejuos molys. |
| `buttons` | `"ok-cancel"` | Rinda: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` voi `none`. |
| `prompt` | `""` | Teksta rinda viers pogom. |
| `modal_width`, `modal_height` | `50`, `10` | Lelums, kuru jis prosa; jis teik nūlykts centrā. |
| `first_focus` | `None` | Vadeikla, kura pyrmuo dabuj tastaturu. |
| `help_topic` | `""` | Kū F1 ruoda, kamār tastatura ir itymā lūgā. |
| `closable` | `True` | Voi styurs `[■]` teik zeimāts i aiztaisa jū. |
| `close_on_outside_click` | `False` | Voi klikšķs uorpus jū atceļ, kai tū dora Esc. |
| `buttons_row` | juo pošys | Dialoga pošys pogys, pādejuos tabulacejis seceibā; sovys uzskaitit ar `buttons: "none"`. |

| Atbiļde | Rinda |
|---|---|
| `accept()` / `None` | OK / Atceļt voi Esc |
| `True` / `False` / `None` | Jā / Nā / Atceļt voi Esc |

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Tab, Shift+Tab | Nuokamuo voi īprīkšejuo vadeikla; dialoga pogys ir pādejuos |
| Alt+burts | Vadeikla, kuruos parakstā itys burts ir atzeimāts ar `~` |
| Enter | Nūklusiejuma poga (OK, Jā) |
| Esc | Atceļt: dialogs atbiļd `None` |

## Verīs ari

- [`Dialog` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
