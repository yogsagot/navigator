<!-- source: 1cf80c3f3072 -->
# Dialog

Уоквирен, центриран, модални оквир са редом дугмади и одговором: `TDialog` из Turbo Vision-а. Свака друга
контрола у овом излогу обично живи у једном таквом. Дијалог је [Modal](modal.md) са дугмадима.

![Дијалог који пита да ли да обрише датотеку, са дугмадима Yes и No](../../en/widgets/shots/dialog.svg)

## У означавању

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

## У Python-у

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

## Покретање и читање одговора

`execute(app)` приказује дијалог и одговара када се он затвори. Руковалац га никада не чека (`await`): покреће задатак
који то чини, иначе петља кадрова застаје у мртвој блокади.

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

Шта дијалог одговара зависи од реда дугмади; OK одговара оним што врати `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `title` | `""` | Натпис на горњој ивици. |
| `buttons` | `"ok-cancel"` | Ред дугмади: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` или `none`. |
| `prompt` | `""` | Ред текста изнад дугмади. |
| `modal_width`, `modal_height` | `50`, `10` | Величина коју тражи; дијалог је центриран. |
| `first_focus` | `None` | Контрола до које тастатура стиже најпре. |
| `help_topic` | `""` | Шта F1 приказује док је тастатура овде. |
| `closable` | `True` | Да ли се угао `[■]` исцртава и затвара дијалог. |
| `close_on_outside_click` | `False` | Да ли га клик изван отказује, као Esc. |
| `buttons_row` | сопствени | Сопствена дугмад дијалога, последња у редоследу Tab-а; своја дугмад наведите уз `buttons: "none"`. |

| Одговор | Ред |
|---|---|
| `accept()` / `None` | OK / Откажи или Esc |
| `True` / `False` / `None` | Да / Не / Откажи или Esc |

## Тастери

| Тастер | Шта ради |
|---|---|
| Tab, Shift+Tab | Следећа или претходна контрола; дугмад дијалога долазе последња |
| Alt+слово | Контрола чији натпис означава то слово знаком `~` |
| Enter | Подразумевано дугме (OK, Да) |
| Esc | Отказивање: дијалог одговара `None` |

## Видети такође

- [`Dialog` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
