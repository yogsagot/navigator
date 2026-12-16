<!-- source: b45439e2b546 -->
# Spinner

یک خانه که تا کار ادامه دارد می‌چرخد: برای کاری که پایانش را نمی‌توان گفت، تا کادری که می‌گوید *Reading file* مانند برنامه‌ای هنگ‌کرده به نظر نیاید. تا وقتی روی صفحه است، خودبه‌خود هر `interval` میلی‌ثانیه یک گام پیش می‌رود.

![کادری که فایلی را می‌خواند، با یک چرخنده که کنار پیامش می‌چرخد](../../en/widgets/shots/spinner.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## در Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

وقتی نصب می‌شود (mount) شروع به چرخیدن می‌کند و وقتی برداشته می‌شود می‌ایستد: چیزی نیست که دستی آغاز یا متوقف کنید. برای ایستاندن آن `interval` را `0` بگذارید، یا وقتی کار تمام شد پنهانش کنید (`visible`).

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `interval` | `100` | میلی‌ثانیه‌ها میان فریم‌ها؛ `0` یا کمتر آن را ایستا نگه می‌دارد. |
| `frame` | `0` | این‌که کدام فریم نشان داده می‌شود؛ برای همیشه بالا می‌شمارد و خانه آن را به پیمانهٔ طول مجموعه نشان می‌دهد. |

| ویژگی سبک | پیش‌فرض | چیست |
|---|---|---|
| `frames` | `auto` | نویسه‌هایی که از میانشان می‌چرخد: `auto` و `dos` (`▌▀▐▄`)، `braille` (`⠋⠙⠹…`) یا `ascii`. |

مقدارهای خودش پس از ساخته شدن داده می‌شوند (`spinner.interval = 0`)، نه به‌صورت آرگومان کلیدواژه‌ای.

## همچنین ببینید

- [`Spinner` در مرجع کتابخانه](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) برای کاری که طولش دانسته است
- [Timer](timer.md)، که روی همان ساعت اجرا می‌شود
