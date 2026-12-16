<!-- source: 2693d2f09389 -->
# Timer

ویجتی نامرئی که هر `interval` میلی‌ثانیه یک `TimerEvent` برمی‌انگیزد، تا هر آنچه درونش جای دارد آن را به‌صورت
`on_timer` رسیدگی کند. چیزی رسم نمی‌کند و جایی نمی‌گیرد: آن را در یک درخت بگذارید و تا وقتی نصب (mount) شده است تیک
می‌زند.

![کادر گفتگویی که می‌گوید تا 10 ثانیهٔ دیگر بسته می‌شود، با متنی که یک زمان‌سنج آن را به‌روز نگه می‌دارد](../../en/widgets/shots/timer.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

زمان‌سنج یک ویژگی را تغییر می‌دهد، و متنی که به آن پیوند داده شده از آن پیروی می‌کند. سطر `on_timer:` در نشانه‌گذاری
دستوری است که در هر تیک اجرا می‌شود؛ برای نام بردن یک متد به جای آن، به زمان‌سنج یک `id` بدهید و در نیمهٔ دست‌نویس
`on_<id>_timer` بنویسید.

## در Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

یک `TimerEvent` مانند هر رویداد فرستاده‌شده‌ای از زمان‌سنج به بیرون می‌رود، پس نزدیک‌ترین ویجتی که `on_timer` دارد آن
را می‌گیرد؛ `True` برگردانید تا بگویید رسیدگی شده است. هر تیک از راه صف رویدادها تحویل داده می‌شود، پس گرداننده مانند
گردانندهٔ یک کلید در یک دسته اجرا می‌شود، و آنچه تغییر می‌دهد در فریم بعدی رسم می‌شود.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `interval` | `1000` | میلی‌ثانیه‌ها میان رویدادها. `0` یا کمتر آن را متوقف می‌کند؛ هر تغییر شمارش را از نو آغاز می‌کند. |

| رویداد | گرداننده | چه چیزی با خود دارد |
|---|---|---|
| `TimerEvent` | `on_timer` | هیچ. |

تنها تا وقتی نصب شده است می‌شمارد: از هنگامی که به یک درخت زنده می‌پیوندد، یا برای درختی که پیش‌تر نصب شده از هنگام
آغاز برنامه، تا وقتی برداشته شود. دوباره گذاشتن آن شمارشی تازه آغاز می‌کند. ساعت آن `call_every` برنامه است؛ برای
تکراری که به ویجت نیاز ندارد، مستقیماً همان را به کار ببرید.

## همچنین ببینید

- [`Timer` در مرجع کتابخانه](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md)، که با همین ساعت می‌چرخد
- [رویدادها، فرمان‌ها و کلیدها](../05-events-commands-keys.md) برای این‌که یک رویداد فرستاده‌شده چگونه سفر می‌کند
