<!-- source: 1cf80c3f3072 -->
# Dialog

Raamitud, keskele paigutatud modaalne aken nuppude rea ja vastusega: Turbo Visioni `TDialog`. Iga teine selle näituse
juhtelement elab tavaliselt ühes neist. Dialoogiaken on nuppudega [Modal](modal.md).

![Dialoogiaken, mis küsib, kas fail kustutada, nuppudega Yes ja No](../../en/widgets/shots/dialog.svg)

## Märgistuses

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

## Pythonis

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

## Käivitamine ja vastuse lugemine

`execute(app)` näitab dialoogiakent ja vastab, kui see suletakse. Käsitleja ei oota seda kunagi: see käivitab
ülesande, mis ootab, muidu jääb kaadritsükkel ummikusse.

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

Vastus sõltub nuppude reast; OK vastab sellega, mida `accept()` tagastab:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `title` | `""` | Pealkiri ülaservas. |
| `buttons` | `"ok-cancel"` | Rida: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` või `none`. |
| `prompt` | `""` | Tekstirida nuppude kohal. |
| `modal_width`, `modal_height` | `50`, `10` | Suurus, mida see küsib; see paigutatakse keskele. |
| `first_focus` | `None` | Juhtelement, kuhu klaviatuur esimesena läheb. |
| `help_topic` | `""` | Mida F1 näitab, kui klaviatuur on siin. |
| `closable` | `True` | Kas nurk `[■]` joonistatakse ja see sulgeb akna. |
| `close_on_outside_click` | `False` | Kas klõps väljaspool tühistab selle, nagu Esc. |
| `buttons_row` | oma | Dialoogiakna enda nupud, tabulatsioonijärjekorras viimased; oma nupud loetlege koos `buttons: "none"`-ga. |

| Vastus | Rida |
|---|---|
| `accept()` / `None` | OK / Loobu või Esc |
| `True` / `False` / `None` | Jah / Ei / Loobu või Esc |

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Tab, Shift+Tab | Järgmine või eelmine juhtelement; dialoogiakna nupud tulevad viimasena |
| Alt+täht | Juhtelement, mille pealdis märgib selle tähe `~`-ga |
| Enter | Vaikenupp (OK, Jah) |
| Esc | Loobu: dialoogiaken vastab `None` |

## Vaata ka

- [`Dialog` teegi teatmikus](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
