<!-- source: 1cf80c3f3072 -->
# Dialog

Баскычтар катары жана жообу бар, алкактуу, борборго коюлган модалдык терезе: Turbo Vision'дун `TDialog` классы. Бул көргөзмөдөгү башка башкаруу элементтеринин дээрлик баары адатта ушундай терезенин ичинде жашайт. Диалог -- баскычтары бар [Modal](modal.md).

![Файлды өчүрүү керекпи деп сураган, Yes жана No баскычтары бар диалог](../../en/widgets/shots/dialog.svg)

## Белгилөөдө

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

## Python'до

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

## Аны иштетүү жана жообун окуу

`execute(app)` диалогду көрсөтөт жана ал жабылганда жооп берет. Иштеткич аны эч качан күтпөйт (await кылбайт): аны күткөн тапшырманы баштайт, болбосо кадрлар цикли тирелип калат (deadlock).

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

Эмне жооп берери баскычтар катарына жараша болот; OK баскычы `accept()` эмне кайтарса, ошону жооп берет:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `title` | `""` | Үстүңкү четтеги аталыш. |
| `buttons` | `"ok-cancel"` | Катар: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` же `none`. |
| `prompt` | `""` | Баскычтардын үстүндөгү бир сап текст. |
| `modal_width`, `modal_height` | `50`, `10` | Ал сураган өлчөм; ал борборго коюлат. |
| `first_focus` | `None` | Клавиатура биринчи бара турган башкаруу элементи. |
| `help_topic` | `""` | Клавиатура ушул жерде турганда F1 эмне көрсөтөт. |
| `closable` | `True` | `[■]` бурчу тартылабы жана аны жабабы. |
| `close_on_outside_click` | `False` | Сырттагы чыкылдатуу аны Esc сыяктуу эле жокко чыгарабы. |
| `buttons_row` | өзүнүкү | Диалогдун Tab тартибинде акыркы турган өз баскычтары; `buttons: "none"` менен өзүңүздүкүн тизмелеңиз. |

| Жооп | Сап |
|---|---|
| `accept()` / `None` | OK / Cancel же Esc |
| `True` / `False` / `None` | Yes / No / Cancel же Esc |

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Tab, Shift+Tab | Кийинки же мурунку башкаруу элементи; диалогдун баскычтары акыркы келет |
| Alt+тамга | Аталышында ошол тамга `~` менен белгиленген башкаруу элементи |
| Enter | Демейки баскыч (OK, Yes) |
| Esc | Жокко чыгаруу: диалог `None` деп жооп берет |

## Ошондой эле караңыз

- [`Dialog` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
