<!-- source: 1cf80c3f3072 -->
# Dialog

Нэг эгнээ товчтой, хариу буцаадаг хүрээтэй, төвд байрласан модал цонх: Turbo Vision-ий `TDialog`. Энэ үзэсгэлэнгийн бусад удирдлагын элемент ихэвчлэн түүний дотор байрладаг. Харилцах цонх бол товчтой [Modal](modal.md) юм.

![Файлыг устгах эсэхийг асууж буй, Yes ба No товчтой харилцах цонх](../../en/widgets/shots/dialog.svg)

## Тэмдэглэгээнд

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

## Python-д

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

## Ажиллуулах ба хариуг унших

`execute(app)` харилцах цонхыг харуулж, хаагдахад нь хариу буцаана. Боловсруулагч түүнийг хэзээ ч await хийдэггүй: үүнийг хийх даалгавар эхлүүлнэ, эс бөгөөс кадрын давталт гацна (deadlock).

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

Хариу нь товчны эгнээнээс хамаарна; OK нь `accept()`-ийн буцаасан бүхнийг хариу болгоно:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `title` | `""` | Дээд ирмэг дээрх бичвэр. |
| `buttons` | `"ok-cancel"` | Эгнээ: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` эсвэл `none`. |
| `prompt` | `""` | Товчнуудын дээрх нэг мөр текст. |
| `modal_width`, `modal_height` | `50`, `10` | Хүсэх хэмжээ; цонх төвд байрлана. |
| `first_focus` | `None` | Гар хамгийн түрүүнд очих удирдлагын элемент. |
| `help_topic` | `""` | Гар энд байх үед F1-ийн харуулах зүйл. |
| `closable` | `True` | `[■]` булан зурагдаж, түүгээр хаагдах эсэх. |
| `close_on_outside_click` | `False` | Гадна талд дарахад Esc-ийн адил цуцлах эсэх. |
| `buttons_row` | өөрийнх | Харилцах цонхны өөрийн товчнууд, Tab-ын дараалалд хамгийн сүүлд; өөрийнхөө товчнуудыг `buttons: "none"`-тэй хамт жагсаана. |

| Хариу | Мөр |
|---|---|
| `accept()` / `None` | OK / Cancel эсвэл Esc |
| `True` / `False` / `None` | Yes / No / Cancel эсвэл Esc |

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Tab, Shift+Tab | Дараагийн эсвэл өмнөх удирдлагын элемент; харилцах цонхны товчнууд хамгийн сүүлд ирнэ |
| Alt+үсэг | Бичвэр нь тухайн үсгийг `~`-ээр тэмдэглэсэн удирдлагын элемент |
| Enter | Анхдагч товч (OK, Yes) |
| Esc | Цуцлах: харилцах цонх `None` хариу буцаана |

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Dialog`](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
