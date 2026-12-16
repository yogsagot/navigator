<!-- source: 712ab3f62a2c -->
# HistoryList

فهرست خط‌هایی که پیش‌تر تایپ شده‌اند، که با دکمهٔ `▐↓▌` کنار یک خط ورودی روی آن باز می‌شود: `THistory` و `THistoryWindow` در Turbo Vision. شما دکمه را می‌گذارید، یک `History`؛ فهرست، یک `HistoryList`، چیزی است که دکمه باز می‌کند. همهٔ دکمه‌هایی که از یک `history_id` نام می‌برند یک فهرست را به اشتراک دارند که میان نشست‌ها در پایگاه داده نگه داشته می‌شود.

![کادر گفتگوی "Find" با تاریخچه‌اش که روی خط باز شده است، مکان‌نما روی مدخل دوم](../../en/widgets/shots/history-list.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

دکمه درست پس از خطش می‌آید و با `link` از خط نام می‌برد. یک [Field](field.md) یک عنوان، یک خط و همین دکمه است در یک جا: `history_id: "find"` روی یک فیلد همهٔ آن چیزی است که لازم است.

## در Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` انباره‌ای است که همهٔ دکمه‌ها به کار می‌برند: `add(id, text)` یک خط را در بالا می‌گذارد (هر فهرست بیست خط نگه می‌دارد، تازه‌ترین در آغاز)، `entries(id)` یکی را بازمی‌خواند، `remove` و `clear` فراموش می‌کنند. فهرست درون تصویر با `History.open()` باز شده است، همان‌گونه که Down در خط می‌کند. این کار نخست `on_key` خود خط را ثبت کرد، پس فهرست روی مدخل دوم باز می‌شود، همانی که پیش از آن بوده است.

برای به یاد سپردن آنچه تایپ می‌شود کار دیگری لازم نیست: پذیرفتن کادر گفتگو هر خط دارای تاریخچه را ثبت می‌کند، و لغو کردن آن هیچ چیز را ثبت نمی‌کند. برای این‌که خودتان این کار را بکنید `button.record()` را فرابخوانید.

### به جای آن، یک فهرست ثابت

دکمه‌ای که `choices` به آن داده شده، به جای تاریخچه همان‌ها را باز می‌کند: فهرستی که برنامه می‌دهد، مانند کاربرانی که می‌توان یک فایل را به آن‌ها داد. هیچ چیز را ثبت نمی‌کند، روی مدخلی که خط از پیش دارد باز می‌شود، و تایپ کردن در آن جستجو می‌کند.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## ویژگی‌ها

`History`، دکمه:

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md)ی که متنش را به یاد می‌سپارد و جایگزین می‌کند. |
| `history_id` | `""` | کدام فهرست؛ همهٔ دکمه‌هایی که از یک شناسه نام می‌برند آن را به اشتراک دارند. |
| `choices` | `[]` | فهرستی ثابت برای باز کردن به جای تاریخچه، هنگامی که خالی نباشد. |

`store` آن `HistoryStore`ی است که می‌خواند، `HISTORY` مگر این‌که برنامه دیگری بدهد. `HistoryList`ی که باز می‌کند یک [ListViewer](list-viewer.md) است که از هر سو یک ستون پهن‌تر از خط و هشت ردیف بلند است، و به اندازهٔ کادر گفتگو بریده می‌شود.

## رویدادها و کلیدها

| کلید | کار آن |
|---|---|
| Down در خط، یا کلیک روی `▐↓▌` | ثبت خط و باز کردن فهرست |
| Enter، دوبار کلیک | گذاشتن مدخل در خط، به طور کامل برگزیده، تا تایپ کردن آن را جایگزین کند |
| Esc | بستن فهرست؛ خط همان‌گونه که بود می‌ماند |
| Del | فراموش کردن مدخل زیر مکان‌نما (تنها در تاریخچه) |
| تایپ کردن | جستجو در یک فهرست `choices`: نخستین مدخلی که چنین آغاز می‌شود |

## همچنین ببینید

- [`History` و `HistoryList` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md)، [InputLine](input-line.md)، [ListViewer](list-viewer.md)
- [پایگاه داده](../12-database.md)
