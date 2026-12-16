<!-- source: 1cf80c3f3072 -->
# Dialog

Bir hatar düwmesi we jogaby bolan çarçuwaly, ortada duran, modal penjire: Turbo Vision-yň `TDialog`-y. Bu sergidäki beýleki dolandyryş elementleriniň hemmesi adatça şeýle penjiräniň içinde ýaşaýar. Dialog penjiresi düwmeleri bolan [Modal](modal.md)-dyr.

![Faýly pozmalymy diýip soraýan, Yes we No düwmeli dialog penjiresi](../../en/widgets/shots/dialog.svg)

## Belgilemede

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

## Python-da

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

## Ony işletmek we jogabyny okamak

`execute(app)` dialog penjiresini görkezýär we ol ýapylanda jogap berýär. Işleýji ony hiç haçan garaşmaýar: ony garaşýan ýumuşy başladýar, ýogsam kadr sikli bir-birine garaşyp gatyp galýar (deadlock).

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

Onuň näme jogap berýändigi düwmeler hataryna bagly; OK `accept()`-iň gaýtarýan islendik zadyny jogap berýär:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `title` | `""` | Ýokarky gyradaky ýazgy. |
| `buttons` | `"ok-cancel"` | Hatar: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` ýa-da `none`. |
| `prompt` | `""` | Düwmeleriň üstündäki bir setir tekst. |
| `modal_width`, `modal_height` | `50`, `10` | Onuň soraýan ölçegi; ol ortada ýerleşdirilýär. |
| `first_focus` | `None` | Klawiaturanyň ilki geçýän dolandyryş elementi. |
| `help_topic` | `""` | Klawiatura şu ýerde wagty F1-iň görkezýän zady. |
| `closable` | `True` | `[■]` burçunyň çyzylyp-çyzylmaýandygy we onuň penjiräni ýapyp-ýapmaýandygy. |
| `close_on_outside_click` | `False` | Daşynda basmagyň, Esc ýaly, ony ýatyryp-ýatyrmaýandygy. |
| `buttons_row` | özüniňki | Dialog penjiresiniň öz düwmeleri, Tab tertibinde iň soňkular; özüňiziňkileri `buttons: "none"` bilen sanaň. |

| Jogap | Setir |
|---|---|
| `accept()` / `None` | OK / Cancel ýa-da Esc |
| `True` / `False` / `None` | Yes / No / Cancel ýa-da Esc |

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Tab, Shift+Tab | Indiki ýa-da öňki dolandyryş elementi; dialog penjiresiniň düwmeleri iň soňda gelýär |
| Alt+harp | Ýazgysynda şol harpy `~` bilen belleýän dolandyryş elementi |
| Enter | Adaty düwme (OK, Yes) |
| Esc | Ýatyrmak: dialog penjiresi `None` jogap berýär |

## Şeýle hem serediň

- [`Dialog` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
