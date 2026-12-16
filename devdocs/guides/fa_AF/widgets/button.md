<!-- source: c05477d6bb32 -->
# Button

جعبه‌ای فشردنی با عنوانی در وسط و سایه‌ای از نیم‌بلوک‌ها: `TButton` از Turbo Vision، همان‌گونه که DOS Navigator آن را
رسم می‌کند. `►` و `◄` دکمه‌ای را نشان می‌دهند که Enter آن را فشار می‌دهد. وقتی فشرده شود، `command` خود را درخواست
می‌کند یا یک کلیک می‌فرستد.

![کادر گفتگویی با دکمهٔ Browse کنار یک فیلد، بالای OK و Cancel](../../en/widgets/shots/button.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

یک دکمه دو ردیف ارتفاع دارد (رویه و سایه‌اش) و یک ستون از رویه‌اش پهن‌تر است. `on_click:` یک گردانندهٔ یک‌سطری است؛
بدون این سطر، کلیک روی فرزندی که `id` دارد به‌صورت `on_<id>_click` به نیمهٔ Python می‌رسد:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## در Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

دکمه‌ای که به جای فرستادن کلیک یک فرمان اجرا می‌کند، آن را به‌صورت `command=` می‌گیرد: یک کلاس یا نمونهٔ فرمان، که
همان‌گونه درخواست می‌شود که یک کلید یا گزینهٔ منو درخواستش می‌کند.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `text` | `""` | عنوان، با یک بخش `~A~` که حرفی را که دکمه را فشار می‌دهد نشان می‌دهد. |
| `default` | `False` | آیا Enter از هر جای کادر گفتگو این دکمه را فشار می‌دهد. یکی در هر کادر گفتگو. |
| `command` | `None` | کلاس یا نمونهٔ فرمانی که هنگام فشردن درخواست می‌شود؛ `None` به جای آن یک کلیک می‌فرستد. |
| `flat` | `False` | بدون سایه رسم می‌شود و رویه تمام مستطیل را پر می‌کند: دکمهٔ کوچک یک‌ردیفی کنار یک خط. |
| `down` | `False` | آیا فشرده رسم می‌شود: زیر موس یا زیر Space نگه داشته شده. |

## رویدادها و کلیدها

| رویداد | چه زمانی |
|---|---|
| `ClickEvent` (`on_click`) | با Enter، Space، Alt+حرف آن یا یک کلیک فشرده شده و `command` ندارد |

| کلید | کار آن |
|---|---|
| Enter، Space | آن را فشار می‌دهد؛ Space هنگام رها شدن کلیک می‌کند |
| Alt+حرف | از هر جای کادر گفتگو صفحه‌کلید را می‌گیرد و فشار می‌دهد |
| Left، Up، Right، Down | صفحه‌کلید را به دکمهٔ همسایه در همان ردیف می‌برد |

کلیک وقتی می‌رسد که دکمهٔ موس روی آن رها شود. راهنمای ابزار آن کلیدهایی را نام می‌برد که آن را فشار می‌دهند.

## همچنین ببینید

- [`Button` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md)، [Dialog](dialog.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)، [رویدادها، فرمان‌ها و کلیدها](../05-events-commands-keys.md)
