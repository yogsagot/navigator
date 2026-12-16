<!-- source: ced21dbcbf18 -->
# ScrollBar

نواری با یک پیکان در هر سر و یک دستگیره (thumb) که نشان می‌دهد یک نما کجای چیزی درازتر از خودش قرار دارد: `TScrollBar` در Turbo Vision. این ابزاری برای موس است و هرگز صفحه‌کلید را نمی‌گیرد؛ کلیدها از آنِ نمای کنار آن‌اند. یک [ListViewer](list-viewer.md) از پیش یکی دارد؛ این صفحه برای نمایی از خود شماست.

![یک نوار پیمایش عمودی و یک افقی در یک کادر گفتگو](../../en/widgets/shots/scroll-bar.svg)

## در نشانه‌گذاری

**نوار پیمایش به جای جابه‌جا کردن خودش، رویداد می‌فرستد.** یک کلیک، یک کشیدن یا چرخ موس یک `ScrollEvent` با مقدار درخواست‌شده برمی‌انگیزد؛ صاحب آن تصمیم می‌گیرد، و نوار (و نمای آن) را با مقدار دادن به `value` جابه‌جا می‌کند:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

یک `value` پیوندخورده (`value: parent.top`) شکل معمول است: آن‌گاه گرداننده به جای آن، چیزی را که به آن پیوند خورده جابه‌جا می‌کند.

## در Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` همین را از کد درخواست می‌کند: رویداد می‌فرستد، و چیزی را جابه‌جا نمی‌کند.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` یا `horizontal`. |
| `value` | `0` | جایی که نما آغاز می‌شود، از 0 تا `maximum`. |
| `maximum` | `0` | بزرگ‌ترین `value`. صفر: چیزی برای پیمایش نیست، یک شیار کامل و بی‌دستگیره. |
| `page` | `1` | یک کلیک روی شیار چه اندازه جابه‌جا می‌کند، و دستگیره با چه درازایی کشیده می‌شود. |
| `step` | `1` | یک کلیک روی یک پیکان چه اندازه جابه‌جا می‌کند. |

| ویژگی سبک | پیش‌فرض | چیست |
|---|---|---|
| `chars` | از آنِ پایانه | پیکان‌ها، شیار و دستگیره از کدام نویسه‌ها کشیده می‌شوند. |

بخش‌هایش `arrow` و `thumb` هستند، تا یک برگهٔ سبک آن‌ها را جدا از شیار رنگ کند.

## رویدادها و موس

| رویداد | چه چیزی با خود دارد | چه زمانی |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: جایی که کاربر خواست برود | یک کلیک، کشیدن دستگیره، چرخ موس |

- فشردن دکمهٔ موس روی یک پیکان به اندازهٔ `step` گام برمی‌دارد، روی شیار به اندازهٔ `page`، و هر دو تا وقتی که روی بخش فشرده‌شده نگه داشته شود تکرار می‌شوند.
- فشردن روی دستگیره آن را می‌کشد: نوار تا رها شدن دکمه موس را در دست دارد.
- چرخ موس با هر پله سه گام جابه‌جا می‌کند.

## همچنین ببینید

- [`ScrollBar` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md)، [TreeView](tree-view.md)
- [رویدادها، فرمان‌ها و کلیدها](../05-events-commands-keys.md)
