<!-- source: 78e589ee2582 -->
# ProgressBar

نواری که با پیش رفتن کار پر می‌شود: `value` از `total`، رسم‌شده با نویسه‌های سنجهٔ DOS Navigator، `█` برای بخش
انجام‌شده و `▒` برای باقی. به همان درازایی است که جادهنده‌اش می‌گوید؛ نوشتن درصد یا شمارشی در کنار آن با شماست.

![یک کادر گفتگو در حال کپی فایل‌ها، نوارش دو پنجم پر و 40% زیر آن](../../en/widgets/shots/progress-bar.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

`value` و `total` را به هر چیزی که کار را می‌شمارد پیوند دهید؛ نوار هر بار که یکی از آن دو تغییر کند بازرسم می‌شود.

## در Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

کاری که روی یک رشته انجام می‌شود گزارشش را در فیلدهای ساده می‌نویسد؛ آن‌ها را روی حلقه (با یک زمان‌سنج یا یک
رویداد فرستاده‌شده) در `value` کپی کنید، هرگز از خود رشته.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `value` | `0` | کار تا کجا پیش رفته است. |
| `total` | `0` | کار تا کجا می‌رود. `0` یا کمتر کاری است که چیزی در آن نیست و انجام‌شده نشان داده می‌شود. |
| `fraction` | محاسبه‌شده | چه اندازه انجام شده، از 0 تا 1. |
| `percent` | محاسبه‌شده | درصد صحیح، رو به پایین گردشده: 100 فقط وقتی کار تمام شده باشد. |

| ویژگی سبک | پیش‌فرض | چیست |
|---|---|---|
| `chars` | `dos` | نویسه‌ها: `dos` (`█▒`) یا `ascii` (`#.`). |
| بخش `::done` | سبک خود ویجت | بخش انجام‌شده، تا یک برگهٔ سبک آن را جدا از باقی رنگ کند. |

بلندی آن به‌طور پیش‌فرض یک ردیف است. اگر `tooltip` خودش را نداشته باشد، نگه داشتن موس روی آن دقیقاً نشان می‌دهد چه
اندازه انجام شده، از چه اندازه، و چه چیزی باقی مانده است.

## همچنین ببینید

- [`ProgressBar` در مرجع کتابخانه](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) برای کاری که پایانش را نمی‌توان دانست
- [حلقهٔ رویداد](../02-event-loop.md) برای گزارش دادن از یک رشته
