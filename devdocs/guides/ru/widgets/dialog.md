<!-- source: 1cf80c3f3072 -->
# Dialog

Окно в рамке, по центру, модальное, с рядом кнопок и ответом: `TDialog` из Turbo Vision. Любой другой элемент
управления этой витрины обычно живёт в нём. Диалог -- это [Modal](modal.md) с кнопками.

![Диалог, спрашивающий, удалить ли файл, с кнопками Да и Нет](../../en/widgets/shots/dialog.svg)

## В разметке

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

## На Python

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

## Запуск и чтение ответа

`execute(app)` показывает диалог и отвечает, когда тот закрывается. Обработчик никогда не ждёт его через await: он
запускает задачу, которая ждёт, иначе цикл кадров попадает во взаимоблокировку.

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

Ответ зависит от ряда кнопок; OK отвечает тем, что возвращает `accept()`:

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

| Свойство | По умолчанию | Что это |
|---|---|---|
| `title` | `""` | Заголовок на верхней кромке. |
| `buttons` | `"ok-cancel"` | Ряд: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` или `none`. |
| `prompt` | `""` | Строка текста над кнопками. |
| `modal_width`, `modal_height` | `50`, `10` | Запрашиваемый размер; диалог выравнивается по центру. |
| `first_focus` | `None` | Элемент управления, на который клавиатура попадает первым. |
| `help_topic` | `""` | Что показывает F1, пока клавиатура здесь. |
| `closable` | `True` | Рисуется ли уголок `[■]` и закрывает ли он диалог. |
| `close_on_outside_click` | `False` | Отменяет ли его щелчок снаружи, как это делает Esc. |
| `buttons_row` | собственный | Собственные кнопки диалога, последние в порядке обхода по Tab; свои перечислите при `buttons: "none"`. |

| Ответ | Ряд |
|---|---|
| `accept()` / `None` | OK / Отмена или Esc |
| `True` / `False` / `None` | Да / Нет / Отмена или Esc |

## Клавиши

| Клавиша | Что делает |
|---|---|
| Tab, Shift+Tab | Следующий или предыдущий элемент управления; кнопки диалога идут последними |
| Alt+буква | Элемент управления, в заголовке которого эта буква отмечена `~` |
| Enter | Кнопка по умолчанию (OK, Да) |
| Esc | Отмена: диалог отвечает `None` |

## См. также

- [`Dialog` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
