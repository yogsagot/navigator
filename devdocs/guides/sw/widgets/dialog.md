<!-- source: 1cf80c3f3072 -->
# Dialog

Kisanduku cha modali chenye fremu, kilicho katikati, chenye safu ya vitufe na jibu: `TDialog` ya Turbo Vision. Kila kidhibiti kingine katika maonyesho haya kwa kawaida huishi ndani ya kimoja. Kisanduku cha mazungumzo ni [Modal](modal.md) yenye vitufe.

![Kisanduku cha mazungumzo kinachouliza kama faili ifutwe, chenye Yes na No](../../en/widgets/shots/dialog.svg)

## Katika markup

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

## Katika Python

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

## Kuiendesha na kusoma jibu

`execute(app)` huonyesha kisanduku na kujibu kinapofungwa. Kishughulikiaji hakikisubiri (await) kamwe: huanzisha kazi (task) inayokisubiri, la sivyo kitanzi cha fremu hukwama (deadlock).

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

Kinachojibu hutegemea safu ya vitufe; *Sawa* hujibu chochote ambacho `accept()` hurudisha:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `title` | `""` | Kichwa kilicho kwenye ukingo wa juu. |
| `buttons` | `"ok-cancel"` | Safu: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` au `none`. |
| `prompt` | `""` | Mstari wa maandishi juu ya vitufe. |
| `modal_width`, `modal_height` | `50`, `10` | Ukubwa unaoombwa; huwekwa katikati. |
| `first_focus` | `None` | Kidhibiti ambacho kibodi huenda kwanza. |
| `help_topic` | `""` | Kile F1 huonyesha wakati kibodi iko humu. |
| `closable` | `True` | Kama kona ya `[■]` huchorwa na kukifunga. |
| `close_on_outside_click` | `False` | Kama mbofyo nje yake hukighairi, kama Esc ifanyavyo. |
| `buttons_row` | vyake vyenyewe | Vitufe vya kisanduku chenyewe, mwisho katika mpangilio wa Tab; orodhesha vyako mwenyewe kwa `buttons: "none"`. |

| Jibu | Safu ya vitufe |
|---|---|
| `accept()` / `None` | Sawa / Ghairi au Esc |
| `True` / `False` / `None` | Ndiyo / Hapana / Ghairi au Esc |

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Tab, Shift+Tab | Kidhibiti kinachofuata au kilichotangulia; vitufe vya kisanduku huja mwisho |
| Alt+herufi | Kidhibiti ambacho maelezo yake huiwekea herufi hiyo alama kwa `~` |
| Enter | Kitufe chaguomsingi (Sawa, Ndiyo) |
| Esc | Ghairi: kisanduku hujibu `None` |

## Tazama pia

- [`Dialog` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
