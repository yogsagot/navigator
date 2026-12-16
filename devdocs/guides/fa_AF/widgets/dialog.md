<!-- source: 1cf80c3f3072 -->
# Dialog

یک کادر مودالِ قاب‌دار و در میانهٔ صفحه، با یک ردیف دکمه و یک پاسخ: `TDialog` در Turbo Vision. هر کنترل دیگری در این ویترین معمولاً درون یکی از این‌ها زندگی می‌کند. کادر گفتگو یک [Modal](modal.md) با دکمه‌هاست.

![کادر گفتگویی که می‌پرسد آیا فایلی پاک شود، با Yes و No](../../en/widgets/shots/dialog.svg)

## در نشانه‌گذاری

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

## در Python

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

## اجرای آن و خواندن پاسخ

`execute(app)` کادر گفتگو را نشان می‌دهد و هنگام بسته شدنش پاسخ می‌دهد. یک گرداننده هرگز منتظر آن نمی‌ماند (await نمی‌کند): وظیفه‌ای را آغاز می‌کند که منتظر می‌ماند، وگرنه حلقهٔ فریم‌ها قفل می‌شود.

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

پاسخ آن به ردیف دکمه‌ها بستگی دارد؛ OK هر آنچه `accept()` برمی‌گرداند را پاسخ می‌دهد:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `title` | `""` | عنوان روی لبهٔ بالایی. |
| `buttons` | `"ok-cancel"` | ردیف دکمه‌ها: `ok`، `ok-cancel`، `ok-cancel-help`، `yes-no`، `yes-no-cancel` یا `none`. |
| `prompt` | `""` | یک خط متن بالای دکمه‌ها. |
| `modal_width`, `modal_height` | `50`, `10` | اندازه‌ای که درخواست می‌کند؛ در میانه قرار می‌گیرد. |
| `first_focus` | `None` | کنترلی که صفحه‌کلید نخست به آن می‌رود. |
| `help_topic` | `""` | آنچه F1 نشان می‌دهد تا وقتی صفحه‌کلید این‌جاست. |
| `closable` | `True` | این‌که گوشهٔ `[■]` رسم شود و آن را ببندد یا نه. |
| `close_on_outside_click` | `False` | این‌که کلیکی بیرون از آن، مانند Esc، آن را لغو کند یا نه. |
| `buttons_row` | از خودش | دکمه‌های خود کادر گفتگو، آخرین در ترتیب Tab؛ برای فهرست کردن دکمه‌های خودتان `buttons: "none"` بگذارید. |

| پاسخ | ردیف |
|---|---|
| `accept()` / `None` | OK / Cancel یا Esc |
| `True` / `False` / `None` | Yes / No / Cancel یا Esc |

## کلیدها

| کلید | کار آن |
|---|---|
| Tab, Shift+Tab | کنترل بعدی یا قبلی؛ دکمه‌های کادر گفتگو در آخر می‌آیند |
| Alt+حرف | کنترلی که عنوانش آن حرف را با `~` نشانه‌گذاری کرده است |
| Enter | دکمهٔ پیش‌فرض (OK، Yes) |
| Esc | لغو: کادر گفتگو `None` پاسخ می‌دهد |

## همچنین ببینید

- [`Dialog` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md)، [ButtonRow](button-row.md)، [GroupBox](group-box.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
