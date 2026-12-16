<!-- source: ca0c83f4b971 -->
# StaticText

قطعه‌ای از متن که شکسته می‌شود و هرگز صفحه‌کلید را نمی‌گیرد: `TStaticText` در Turbo Vision. سخنان خود کادر گفتگو
در آن قرار می‌گیرند. عنوانی که از آنِ یک کنترل است و آن را فوکوس می‌دهد به جای آن یک [Label](label.md) است.

![متن ثابت در یک کادر گفتگو: یک بند شکسته‌شده و یک خط در وسط](../../en/widgets/shots/static-text.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` یک ردیف بلندی دارد مگر آنکه چیز دیگری بگوید: برای متن شکسته‌شده به آن `height` بدهید.

## در Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

آنچه را می‌گوید با مقداردهی `text` تغییر دهید؛ بازرسم می‌شود.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `text` | `""` | متن. می‌تواند خط‌های تازه و یک بخش `~A~` داشته باشد که به رنگ میانبر رسم می‌شود. |
| `align` | `"left"` | `left`، `center` یا `right`، برای هر خط جداگانه. |
| `wrap` | `False` | خطی را که از ویجت درازتر است به خط بعدی می‌شکند؛ اگر خاموش باشد، خط بریده می‌شود. |
| `links` | `False` | یک نشانی `http://` یا `https://` را در متن به صورت پیوندی می‌نویسد که پایانه می‌تواند بازش کند. |

## همچنین ببینید

- [`StaticText` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md)، [Button](button.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
