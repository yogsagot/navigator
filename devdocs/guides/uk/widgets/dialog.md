<!-- source: 1cf80c3f3072 -->
# Dialog

Модальне вікно в рамці, вирівняне по центру, з рядом кнопок і відповіддю: `TDialog` із Turbo Vision. Кожен інший
елемент керування з цієї вітрини зазвичай живе в такому вікні. Діалог -- це [Modal](modal.md) із кнопками.

![Діалог, що питає, чи стерти файл, із кнопками Yes і No](../../en/widgets/shots/dialog.svg)

## У розмітці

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

## У Python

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

## Як запустити й прочитати відповідь

`execute(app)` показує діалог і повертає відповідь, коли той закривається. Обробник ніколи не чекає на нього через
await: він запускає завдання, яке чекає, інакше цикл кадрів зайде в глухий кут.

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

Що саме повертає діалог, залежить від ряду кнопок; OK повертає те, що повертає `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `title` | `""` | Надпис на верхньому краї. |
| `buttons` | `"ok-cancel"` | Ряд кнопок: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` або `none`. |
| `prompt` | `""` | Рядок тексту над кнопками. |
| `modal_width`, `modal_height` | `50`, `10` | Розмір, який він запитує; діалог вирівнюється по центру. |
| `first_focus` | `None` | Елемент керування, до якого клавіатура переходить першим. |
| `help_topic` | `""` | Що показує F1, поки клавіатура тут. |
| `closable` | `True` | Чи малюється кут `[■]` і чи закриває він діалог. |
| `close_on_outside_click` | `False` | Чи скасовує його клацання поза ним, як Esc. |
| `buttons_row` | власний | Власні кнопки діалогу, останні в порядку переходу клавішею Tab; перелічіть свої разом із `buttons: "none"`. |

| Відповідь | Рядок |
|---|---|
| `accept()` / `None` | OK / Cancel або Esc |
| `True` / `False` / `None` | Yes / No / Cancel або Esc |

## Клавіші

| Клавіша | Що робить |
|---|---|
| Tab, Shift+Tab | Наступний або попередній елемент керування; кнопки діалогу йдуть останніми |
| Alt+літера | Елемент керування, надпис якого позначає цю літеру через `~` |
| Enter | Типова кнопка (OK, Yes) |
| Esc | Скасувати: діалог повертає `None` |

## Див. також

- [`Dialog` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
