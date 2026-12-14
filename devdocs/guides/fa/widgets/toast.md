<!-- source: 4c2eabd8dc21 -->
# Toast

خبری گذرا: جعبهٔ قاب‌دار کوچکی که می‌گوید چیزی رخ داد، مثلاً کپی‌ای در پس‌زمینه تمام شد، و پس از چند ثانیه یا با یک
کلیک خودش می‌رود. این اعلان کوتاه (toast) هرگز صفحه‌کلید را نمی‌گیرد و منتظر هیچ پاسخی نمی‌ماند؛ برای آن، یک
[Dialog](dialog.md) به کار ببرید.

![یک اعلان کوتاه با عنوان Copy که می‌گوید 12 files copied، در پایین سمت راست صفحه](../../en/widgets/shots/toast.svg)

## در نشانه‌گذاری

اعلان کوتاه وقتی چیزی رخ می‌دهد ساخته می‌شود، پس به جای اعلام شدن، از یک گرداننده نمایش داده می‌شود. با این حال
یک پنجره می‌تواند جایی از آنِ خودش به آن بدهد:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` یک اعلان کوتاه اعلام‌شده را برای همیشه نگه می‌دارد. اعلانی که خودش برود از درخت برداشته می‌شود و
نشانه‌گذاری دفعهٔ بعد چیزی برای نشان دادن نخواهد داشت.

## در Python

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

آن را به ویجتی که رویش نمایش داده می‌شود بیفزایید، معمولاً ریشه: `app.root.add(toast)`. بلندی و پهنای آن پیوند
داده می‌شوند، نه مقداردهی، وگرنه چیدمان ریشه آن را به بزرگی صفحه می‌کند؛ `x` و `y` را هم پیوند دهید تا با تغییر
اندازه در گوشه بماند. `seconds` خود را از لحظه‌ای که نصب می‌شود می‌شمارد، و وقتی این زمان بگذرد یا روی آن کلیک شود
خودش را برمی‌دارد؛ برای باخبر شدن از آن، یک تابع فراخواندنی به `gone` بدهید، مثلاً برای جمع کردن پشته‌ای از آن‌ها:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` یکی را فوراً برمی‌دارد.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `text` | `""` | آنچه می‌گوید، روی یک خط. |
| `title` | `""` | روی لبهٔ بالایی، همان‌طور که عنوان یک پنجره است. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | چه مدت نمایش داده می‌ماند؛ `0.0` یا کمتر یعنی تا کلیک. عدد اعشاری: `seconds=0` پذیرفته نمی‌شود. |
| `natural_width` | محاسبه‌شده | پهنایی که دوست دارد داشته باشد: متن با یک فاصله و قاب در هر طرف، یا جای عنوان. |
| `gone` | `None` | پس از رفتن اعلان کوتاه، با آن فراخوانده می‌شود. |

بلندی آن 3 ردیف است. کلیک چپ روی آن کنارش می‌گذارد. رنگ‌هایش از آنِ قاعدهٔ `Toast` در برگهٔ سبک است، که در
پوسته‌های Navigator همان رنگ‌های راهنمای ابزار است.

## همچنین ببینید

- [`Toast` در مرجع کتابخانه](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md)، جعبهٔ دیگری که خودش می‌آید و می‌رود
- [Dialog](dialog.md) برای پیامی که منتظر پاسخ می‌ماند
