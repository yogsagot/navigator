<!-- source: 1cf80c3f3072 -->
# Dialog

Koadro markoduna, erdiratua eta modala, botoi-errenkada bat eta erantzun bat dituena: Turbo Vision-en `TDialog`.
Erakusleiho honetako beste kontrol guztiak normalean horietako baten barruan bizi dira. Elkarrizketa-koadroa botoiak
dituen [Modal](modal.md) bat da.

![Fitxategi bat ezabatu ala ez galdetzen duen elkarrizketa-koadroa, Yes eta No botoiekin](../../en/widgets/shots/dialog.svg)

## Markaketan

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

## Pythonen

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

## Exekutatzea eta erantzuna irakurtzea

`execute(app)` metodoak elkarrizketa-koadroa erakusten du eta hura ixten denean erantzuten du. Kudeatzaile batek ez du
inoiz itxaroten (`await`): itxaroten duen ataza bat abiarazten du; bestela, fotograma-begizta blokeatu egiten da.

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

Zer erantzuten duen botoi-errenkadaren araberakoa da; OK botoiak `accept()` metodoak itzultzen duena erantzuten du:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `title` | `""` | Goiko ertzeko izenburua. |
| `buttons` | `"ok-cancel"` | Errenkada: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` edo `none`. |
| `prompt` | `""` | Botoien gaineko testu-lerro bat. |
| `modal_width`, `modal_height` | `50`, `10` | Eskatzen duen tamaina; erdiratuta dago. |
| `first_focus` | `None` | Teklatua lehenik joaten zaion kontrola. |
| `help_topic` | `""` | Teklatua hemen dagoen bitartean F1 teklak erakusten duena. |
| `closable` | `True` | `[■]` izkina margotzen den eta hark ixten duen. |
| `close_on_outside_click` | `False` | Kanpoko klik batek, Esc teklak bezala, bertan behera uzten duen. |
| `buttons_row` | berea | Elkarrizketa-koadroaren beraren botoiak, tabulazio-ordenaren azkenak; zerrendatu zureak `buttons: "none"` jarrita. |

| Erantzuna | Errenkada |
|---|---|
| `accept()` / `None` | OK / Utzi edo Esc |
| `True` / `False` / `None` | Bai / Ez / Utzi edo Esc |

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Tab, Shift+Tab | Hurrengo edo aurreko kontrola; elkarrizketa-koadroaren botoiak azkenak dira |
| Alt+letra | Bere etiketan letra hori `~` ikurrarekin markatzen duen kontrola |
| Enter | Botoi lehenetsia (OK, Bai) |
| Esc | Utzi: elkarrizketa-koadroak `None` erantzuten du |

## Ikusi hauek ere

- [`Dialog` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
