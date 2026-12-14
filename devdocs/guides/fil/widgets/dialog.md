<!-- source: 1cf80c3f3072 -->
# Dialog

Kahong may frame, nakagitna at modal, na may hilera ng mga button at isang sagot: ang `TDialog` ng Turbo Vision.
Karaniwang nasa loob ng isa nito ang bawat iba pang control sa showroom na ito. Ang dialog box ay isang
[Modal](modal.md) na may mga button.

![Dialog box na nagtatanong kung buburahin ang isang file, may Yes at No](../../en/widgets/shots/dialog.svg)

## Sa markup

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

## Sa Python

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

## Pagpapatakbo nito at pagbasa ng sagot

Ipinapakita ng `execute(app)` ang dialog box at sumasagot ito kapag nagsara ito. Hindi ito kailanman hinihintay
(`await`) ng isang handler: nagsisimula ang handler ng task na siyang maghihintay, kung hindi ay magde-deadlock ang
frame loop.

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

Nakadepende ang isinasagot nito sa hilera ng mga button; isinasagot ng OK ang anumang ibinabalik ng `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `title` | `""` | Ang caption sa itaas na gilid. |
| `buttons` | `"ok-cancel"` | Ang hilera: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` o `none`. |
| `prompt` | `""` | Isang linya ng teksto sa itaas ng mga button. |
| `modal_width`, `modal_height` | `50`, `10` | Ang laking hinihingi nito; nakagitna ito. |
| `first_focus` | `None` | Ang control na unang pupuntahan ng keyboard. |
| `help_topic` | `""` | Ang ipinapakita ng F1 habang nandito ang keyboard. |
| `closable` | `True` | Kung iginuguhit ang sulok na `[■]` at kung isinasara nito ang dialog box. |
| `close_on_outside_click` | `False` | Kung kinakansela ito ng click sa labas, gaya ng Esc. |
| `buttons_row` | ang sarili nito | Ang sariling mga button ng dialog box, huli sa tab order; ilista ang sarili mo kasama ang `buttons: "none"`. |

| Sagot | Hilera |
|---|---|
| `accept()` / `None` | OK / Cancel o Esc |
| `True` / `False` / `None` | Yes / No / Cancel o Esc |

## Mga key

| Key | Ginagawa nito |
|---|---|
| Tab, Shift+Tab | Ang susunod o naunang control; huli ang mga button ng dialog box |
| Alt+titik | Ang control na minamarkahan ng caption ang titik na iyon gamit ang `~` |
| Enter | Ang default na button (OK, Yes) |
| Esc | Cancel: sumasagot ang dialog box ng `None` |

## Tingnan din

- [`Dialog` sa sanggunian ng library](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
