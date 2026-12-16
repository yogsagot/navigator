<!-- source: 1cf80c3f3072 -->
# Dialog

Қуттии модалии чаҳорчӯбадор дар марказ, бо қатори тугмаҳо ва ҷавоб: `TDialog`-и Turbo Vision. Ҳар унсури идоракунии
дигари ин намоишгоҳ одатан дар яке аз онҳо ҷой дорад. Равзанаи гуфтугӯ [Modal](modal.md)-и тугмадор аст.

![Равзанаи гуфтугӯ, ки мепурсад, ки оё файл нест карда шавад, бо Yes ва No](../../en/widgets/shots/dialog.svg)

## Дар нишонагузорӣ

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

## Дар Python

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

## Иҷро кардан ва хондани ҷавоб

`execute(app)` равзанаи гуфтугӯро нишон медиҳад ва ҳангоми пӯшидани он ҷавоб медиҳад. Коркардкунанда ҳеҷ гоҳ онро
интизор (await) намешавад: он вазифаеро оғоз мекунад, ки интизор мешавад, вагарна даври кадрҳо ба бунбаст (deadlock)
меафтад.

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

Ҷавоб аз қатори тугмаҳо вобаста аст; OK ҳар чиро, ки `accept()` баргардонад, ҷавоб медиҳад:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `title` | `""` | Унвон дар канори болоӣ. |
| `buttons` | `"ok-cancel"` | Қатор: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` ё `none`. |
| `prompt` | `""` | Сатри матн дар болои тугмаҳо. |
| `modal_width`, `modal_height` | `50`, `10` | Андозае, ки мехоҳад; дар марказ ҷойгир мешавад. |
| `first_focus` | `None` | Унсури идоракунӣ, ки клавиатура аввал ба он меравад. |
| `help_topic` | `""` | Он чи F1 нишон медиҳад, вақте ки клавиатура дар ин ҷост. |
| `closable` | `True` | Оё гӯшаи `[■]` кашида мешавад ва равзанаро мепӯшад. |
| `close_on_outside_click` | `False` | Оё зер кардан берун аз он, мисли Esc, онро бекор мекунад. |
| `buttons_row` | тугмаҳои худаш | Тугмаҳои худии равзанаи гуфтугӯ, охирин дар тартиби Tab; бо `buttons: "none"` тугмаҳои худатонро номбар кунед. |

| Ҷавоб | Сатр |
|---|---|
| `accept()` / `None` | OK / Бекор ё Esc |
| `True` / `False` / `None` | Ҳа / Не / Бекор ё Esc |

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Tab, Shift+Tab | Унсури идоракунии навбатӣ ё пешина; тугмаҳои равзанаи гуфтугӯ дар охир меоянд |
| Alt+ҳарф | Унсури идоракуние, ки навиштаҷоташ ин ҳарфро бо `~` ишора мекунад |
| Enter | Тугмаи пешфарз (OK, Ҳа) |
| Esc | Бекор: равзанаи гуфтугӯ `None` ҷавоб медиҳад |

## Инчунин нигаред

- [`Dialog` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
