<!-- source: 1cf80c3f3072 -->
# Dialog

Мадальнае акно ў рамцы, выраўнаванае па цэнтры, з радам кнопак і адказам: `TDialog` з Turbo Vision. Звычайна ў ім
жыве кожны іншы элемент кіравання гэтай вітрыны. Дыялог — гэта [Modal](modal.md) з кнопкамі.

![Дыялог, які пытаецца, ці сцерці файл, з кнопкамі Yes і No](../../en/widgets/shots/dialog.svg)

## У разметцы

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

## Запуск і чытанне адказу

`execute(app)` паказвае дыялог і адказвае, калі ён закрываецца. Апрацоўшчык ніколі не чакае яго праз `await`:
ён запускае задачу, якая чакае, інакш цыкл кадраў завісне ва ўзаемным блакаванні.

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

Што ён адказвае, залежыць ад раду кнопак; *OK* адказвае тым, што вяртае `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `title` | `""` | Подпіс на верхнім краі. |
| `buttons` | `"ok-cancel"` | Рад: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` або `none`. |
| `prompt` | `""` | Радок тэксту над кнопкамі. |
| `modal_width`, `modal_height` | `50`, `10` | Памер, які ён просіць; ён выраўноўваецца па цэнтры. |
| `first_focus` | `None` | Элемент кіравання, да якога клавіятура трапляе першым. |
| `help_topic` | `""` | Што паказвае F1, пакуль клавіятура тут. |
| `closable` | `True` | Ці маляваць кут `[■]`, які закрывае акно. |
| `close_on_outside_click` | `False` | Ці скасоўвае яго пстрычка звонку, як Esc. |
| `buttons_row` | уласны | Уласныя кнопкі дыялогу, апошнія ў парадку абыходу па Tab; пералічыце свае разам з `buttons: "none"`. |

| Адказ | Радок |
|---|---|
| `accept()` / `None` | *OK* / *Скасаваць* або Esc |
| `True` / `False` / `None` | *Так* / *Не* / *Скасаваць* або Esc |

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Tab, Shift+Tab | Наступны або папярэдні элемент кіравання; кнопкі дыялогу ідуць апошнімі |
| Alt+літара | Элемент кіравання, у подпісе якога гэтая літара пазначана `~` |
| Enter | Кнопка па змаўчанні (*OK*, *Так*) |
| Esc | Скасаванне: дыялог адказвае `None` |

## Глядзіце таксама

- [`Dialog` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
