<!-- source: 1cf80c3f3072 -->
# Dialog

Модална кутия с рамка, центрирана, с ред бутони и отговор: `TDialog` на Turbo Vision. Всяка друга контрола от тази
витрина обикновено живее в такава. Диалоговият прозорец е [Modal](modal.md) с бутони.

![Диалогов прозорец, който пита дали да изтрие файл, с Yes и No](../../en/widgets/shots/dialog.svg)

## В маркирането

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

## В Python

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

## Стартиране и четене на отговора

`execute(app)` показва диалоговия прозорец и отговаря, когато той се затвори. Обработчикът никога не го изчаква с
await: той стартира задача, която го прави, иначе цикълът на кадрите блокира (deadlock).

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

Какво отговаря зависи от реда бутони; OK отговаря с това, което върне `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `title` | `""` | Надписът на горния ръб. |
| `buttons` | `"ok-cancel"` | Редът: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` или `none`. |
| `prompt` | `""` | Ред текст над бутоните. |
| `modal_width`, `modal_height` | `50`, `10` | Размерът, който иска; центрира се. |
| `first_focus` | `None` | Контролата, към която клавиатурата отива първо. |
| `help_topic` | `""` | Какво показва F1, докато клавиатурата е тук. |
| `closable` | `True` | Дали ъгълът `[■]` се изрисува и го затваря. |
| `close_on_outside_click` | `False` | Дали щракване извън него го отказва, както Esc. |
| `buttons_row` | собственият му | Собствените бутони на диалоговия прозорец, последни в реда на Tab; изброете свои с `buttons: "none"`. |

| Отговор | Ред |
|---|---|
| `accept()` / `None` | OK / Отказ или Esc |
| `True` / `False` / `None` | Да / Не / Отказ или Esc |

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Tab, Shift+Tab | Следващата или предишната контрола; бутоните на диалоговия прозорец са последни |
| Alt+буква | Контролата, чийто надпис отбелязва тази буква с `~` |
| Enter | Бутонът по подразбиране (OK, Да) |
| Esc | Отказ: диалоговият прозорец отговаря с `None` |

## Вижте също

- [`Dialog` в справочника на библиотеката](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
