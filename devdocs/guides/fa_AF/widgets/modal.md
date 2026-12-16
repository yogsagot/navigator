<!-- source: a743ccc0260b -->
# Modal

جعبه‌ای ثابت، در وسط و قاب‌دار که تا بسته شدنش همهٔ ورودی را نگه می‌دارد: قاب، عنوان و نماد بستنی که هر
[Dialog](dialog.md) دارد، بدون دکمه‌ها و پاسخ. آن را برای جعبه‌ای به کار ببرید که چیزی را نشان می‌دهد و با کد برداشته
می‌شود، مانند «لطفاً صبر کنید»؛ برای هر چیزی که می‌پرسد، یک `Dialog` به کار ببرید.

![جعبهٔ مودالی که می‌گوید در حال خواندن یک پوشه است](../../en/widgets/shots/modal.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

اندازه به `modal_width` و `modal_height` پیوند داده شده است و جعبه در وسط قرار می‌گیرد: این دو را تنظیم کنید، هرگز
`width` و `height` را، وگرنه جعبه هنگام نمایش به اندازهٔ کل صفحه کشیده می‌شود.

## در Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

یک مودال `execute()` ندارد: آن را با `overlay()` برنامه نمایش دهید و با `close()` بردارید. تا وقتی نمایان است،
کلیدها و کلیک‌های بیرون از آن به هیچ جا نمی‌رسند، و هنگام بسته شدن، فوکوس به جایی که بود بازمی‌گردد.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `title` | `""` | در وسط لبهٔ بالا، با یک فاصله در هر طرف. |
| `modal_width`، `modal_height` | `50`، `10` | اندازه‌ای که درخواست می‌کند؛ در وسط قرار می‌گیرد. |
| `closable` | `True` | آیا گوشهٔ `[■]` رسم می‌شود و کلیک روی آن جعبه را می‌بندد. |
| `first_focus` | `None` | کنترلی که صفحه‌کلید نخست به آن می‌رود، یا نخستین کنترل در ترتیب Tab. |
| `help_topic` | `""` | آنچه F1 نشان می‌دهد تا وقتی صفحه‌کلید این‌جاست. |

ویژگی‌های سبک: `border` (به‌طور پیش‌فرض `double`) و بخش‌های `::title` و `::icon`. یک مودال سایه می‌اندازد.

## کلیدها

| کلید | کار آن |
|---|---|
| Alt+حرف | کنترلی را فعال می‌کند که عنوانش آن حرف را با `~` علامت زده است |

Tab و Esc از آنِ [Dialog](dialog.md) هستند؛ یک مودال ساده آن‌ها را به کنترل‌هایش وامی‌گذارد.

## همچنین ببینید

- [`Modal` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md)، [Window](window.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
