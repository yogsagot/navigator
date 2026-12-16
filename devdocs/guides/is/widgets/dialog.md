<!-- source: 1cf80c3f3072 -->
# Dialog

Innrammaður, miðjaður, einráður (modal) kassi með röð hnappa og svari: `TDialog` úr Turbo Vision. Allar aðrar stýringar í þessum sýningarsal búa yfirleitt í einum slíkum. Svargluggi er [Modal](modal.md) með hnöppum.

![Svargluggi sem spyr hvort eyða eigi skrá, með Yes og No](../../en/widgets/shots/dialog.svg)

## Í ívafi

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

## Í Python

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

## Að keyra hann og lesa svarið

`execute(app)` sýnir svargluggann og svarar þegar honum er lokað. Meðhöndlari bíður aldrei eftir honum (await): hann ræsir verk sem gerir það, annars læsist rammalykkjan.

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

Hverju hann svarar fer eftir hnapparöðinni; OK svarar hverju sem `accept()` skilar:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `title` | `""` | Yfirskriftin á efri brúninni. |
| `buttons` | `"ok-cancel"` | Röðin: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` eða `none`. |
| `prompt` | `""` | Textalína fyrir ofan hnappana. |
| `modal_width`, `modal_height` | `50`, `10` | Stærðin sem hann biður um; hann er miðjaður. |
| `first_focus` | `None` | Stýringin sem lyklaborðið fer fyrst á. |
| `help_topic` | `""` | Það sem F1 sýnir meðan lyklaborðið er hér inni. |
| `closable` | `True` | Hvort hornið `[■]` er teiknað og lokar honum. |
| `close_on_outside_click` | `False` | Hvort smellur utan hans hættir við hann, eins og Esc gerir. |
| `buttons_row` | hans eigin | Eigin hnappar svargluggans, síðastir í Tab-röðinni; teldu upp þína eigin með `buttons: "none"`. |

| Svar | Röð |
|---|---|
| `accept()` / `None` | OK / Hætta við eða Esc |
| `True` / `False` / `None` | Já / Nei / Hætta við eða Esc |

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Tab, Shift+Tab | Næsta eða fyrri stýring; hnappar svargluggans koma síðastir |
| Alt+stafur | Stýringin sem merkir þann staf með `~` í yfirskrift sinni |
| Enter | Sjálfgefni hnappurinn (OK, Já) |
| Esc | Hætta við: svarglugginn svarar `None` |

## Sjá einnig

- [`Dialog` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
