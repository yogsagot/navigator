<!-- source: 1cf80c3f3072 -->
# Dialog

Qutiyeke modal, bi çarçove û li navendê, bi rêzeke bişkojkan û bersivekê: `TDialog`-a Turbo Vision. Her kontrola din a di vê pêşangehê de bi gelemperî di yekê de dijî. Diyalogek [Modal](modal.md)-ek bi bişkojkan e.

![Diyalogek ku dipirse ka pelek were jêbirin, bi Yes û No](../../en/widgets/shots/dialog.svg)

## Di nîşankirinê de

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

## Di Python-ê de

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

## Xebitandina wê û xwendina bersivê

`execute(app)` diyalogê nîşan dide û dema ku tê girtin bersiv dide. Handler (destgirê bûyeran) qet li benda wê namîne: ew erkekê (task) dide destpêkirin ku li bendê dimîne, an na xeleka çarçoveyan diqefile (deadlock).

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

Bersiv bi rêza bişkojkan ve girêdayî ye; OK çi ku `accept()` vegerîne bersiv dide:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `title` | `""` | Sernavê li ser keviya jorîn. |
| `buttons` | `"ok-cancel"` | Rêz: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` an `none`. |
| `prompt` | `""` | Rêzeke nivîsê li jora bişkojkan. |
| `modal_width`, `modal_height` | `50`, `10` | Mezinahiya ku dixwaze; li navendê tê danîn. |
| `first_focus` | `None` | Kontrola ku klavye pêşî diçê. |
| `help_topic` | `""` | Dema ku klavye li vir e, F1 çi nîşan dide. |
| `closable` | `True` | Gelo quncika `[■]` tê xêz kirin û wê digire. |
| `close_on_outside_click` | `False` | Gelo tikandinek li derve wê betal dike, wek Esc. |
| `buttons_row` | ya wê bi xwe | Bişkojkên diyalogê bi xwe, di rêza Tab-ê de herî dawî; yên xwe bi `buttons: "none"` rêz bike. |

| Bersiv | Rêz |
|---|---|
| `accept()` / `None` | OK / Cancel an Esc |
| `True` / `False` / `None` | Yes / No / Cancel an Esc |

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Tab, Shift+Tab | Kontrola din an ya berê; bişkojkên diyalogê herî dawî tên |
| Alt+tîp | Kontrola ku sernavê wê ew tîp bi `~` nîşan dike |
| Enter | Bişkojka standard (OK, Yes) |
| Esc | Betal: diyalog `None` bersiv dide |

## Binêre jî

- [`Dialog` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
