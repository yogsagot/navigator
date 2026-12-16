<!-- source: 1cf80c3f3072 -->
# Dialog

Врамен, центриран, модален прозорец со ред копчиња и одговор: `TDialog` од Turbo Vision. Секоја друга контрола од оваа изложба обично живее во еден. Дијалогот е [Modal](modal.md) со копчиња.

![Дијалог што прашува дали да се избрише датотека, со Yes и No](../../en/widgets/shots/dialog.svg)

## Во јазикот за означување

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

## Во Python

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

## Извршување и читање на одговорот

`execute(app)` го прикажува дијалогот и одговара кога ќе се затвори. Ракувачот никогаш не го чека: тој стартува задача што го чека, инаку циклусот на кадри се заглавува.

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

Што одговара зависи од редот копчиња; OK го одговара она што го враќа `accept()`:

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

| Својство | Основно | Што е |
|---|---|---|
| `title` | `""` | Натписот на горниот раб. |
| `buttons` | `"ok-cancel"` | Редот: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` или `none`. |
| `prompt` | `""` | Ред текст над копчињата. |
| `modal_width`, `modal_height` | `50`, `10` | Големината што ја бара; центриран е. |
| `first_focus` | `None` | Контролата до која прво оди тастатурата. |
| `help_topic` | `""` | Што прикажува F1 додека тастатурата е тука. |
| `closable` | `True` | Дали аголот `[■]` се исцртува и го затвора. |
| `close_on_outside_click` | `False` | Дали клик надвор од него го откажува, како Esc. |
| `buttons_row` | неговиот сопствен | Сопствените копчиња на дијалогот, последни во редоследот со Tab; наведете свои со `buttons: "none"`. |

| Одговор | Ред |
|---|---|
| `accept()` / `None` | OK / *Откажи* или Esc |
| `True` / `False` / `None` | *Да* / *Не* / *Откажи* или Esc |

## Тастери

| Тастер | Што прави |
|---|---|
| Tab, Shift+Tab | Следната или претходната контрола; копчињата на дијалогот се последни |
| Alt+буква | Контролата чиј натпис ја означува таа буква со `~` |
| Enter | Основното копче (OK, *Да*) |
| Esc | Откажување: дијалогот одговара `None` |

## Видете исто така

- [`Dialog` во референцата за библиотеката](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
