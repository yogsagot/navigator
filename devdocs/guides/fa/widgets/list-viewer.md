<!-- source: 5b7e60cc24ee -->
# ListViewer

یک فهرست پیمایش‌پذیر با مکان‌نما، درون قابی از آنِ خودش: `TListViewer` در Turbo Vision. ردیف‌هایش را خودش رسم می‌کند، پس یک ردیف هر مقداری است و هرگز یک ویجت نیست؛ وقتی فهرست از ردیف‌هایش بلندتر شود، یک نوار پیمایش روی قاب سمت راست پدیدار می‌شود. [TreeView](tree-view.md)، [FileList](file-list.md) و [HistoryList](history-list.md) فهرست‌هایی از این نوع‌اند.

![فهرستی از طرح‌های رنگی در یک کادر گفتگو، با مکان‌نما روی "nord"](../../en/widgets/shots/list-viewer.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

در یک کادر گفتگو، فهرست بدون قاب خودش (`framed: False`) می‌آید، همان‌گونه که در DOS Navigator بود: قاب کادر گفتگو بس است و نوار پیمایش آخرین ستون را می‌گیرد. `items` و `cursor` مقدار اولیه می‌گیرند و هرگز پیوند نمی‌خورند: فهرست مکان‌نما را خودش جابه‌جا می‌کند، و یک فهرست برای آنکه تغییرکرده به شمار آید جایگزین می‌شود، نه آنکه درجا تغییر کند (`schemes.items = [*schemes.items, "ember"]`).

## در Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` موردی است که زیر مکان‌نماست (`schemes.selected == "nord"`)، یا در فهرست خالی `None`.

اینکه یک ردیف چه می‌گوید، عنوان‌های قاب و معنای Enter، متدهایی برای بازنویسی‌اند:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `items` | `[]` | آنچه فهرست می‌شود. مقدار اولیه می‌گیرد، هرگز پیوند نمی‌خورد؛ برای تغییرش آن را جایگزین کنید. |
| `cursor` | `0` | ردیفی که مکان‌نما روی آن است. مقدار اولیه می‌گیرد، هرگز پیوند نمی‌خورد. |
| `scroll` | `0` | نخستین ردیف نمایش‌داده‌شده؛ خودبه‌خود مکان‌نما را دنبال می‌کند. |
| `header` | `0` | سطرهایی که زیر قاب بالایی نگه داشته می‌شوند، برای سرعنوان ستون‌ها. |
| `framed` | `True` | اینکه فهرست قاب خودش را رسم کند یا نه؛ اگر خاموش باشد، نوار پیمایش آخرین ستون را می‌گیرد. |
| `tooltips` | `[]` | یک راهنمای ابزار برای هر مورد، به ترتیب موردها. |
| `page_keys` | `True` | اینکه PgUp و PgDn فهرست را صفحه به صفحه جابه‌جا کنند یا نه؛ اگر خاموش باشد، به بیرون (به یک نمای زبانه‌ای) سپرده می‌شوند. |
| `error` | `None` | پیامی که به جای ردیف‌ها نشان داده می‌شود. |

ردیف مکان‌نما فقط تا وقتی فهرست صفحه‌کلید را دارد نمایش داده می‌شود.

## کلیدها

| کلید | کار آن |
|---|---|
| Up، Down | ردیف قبلی یا بعدی |
| PgUp، PgDn | یک صفحه بالا یا پایین |
| Home، End | نخستین یا آخرین ردیف |
| Enter | `choose()`: هیچ، تا وقتی زیرکلاسی چیزی بگوید |

یک کلیک مکان‌نما را جابه‌جا می‌کند و دکمهٔ نگه‌داشته آن را می‌کشد و از لبه‌ها فراتر پیمایش می‌کند؛ دوبار کلیک همان `choose()` است؛ چرخ ماوس سه ردیف پیمایش می‌کند.

## همچنین ببینید

- [`ListViewer` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md)، [FileList](file-list.md)، [HistoryList](history-list.md)، [ScrollBar](scroll-bar.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
