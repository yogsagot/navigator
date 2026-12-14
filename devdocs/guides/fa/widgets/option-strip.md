<!-- source: 0c7682ce2495 -->
# OptionStrip

ردیفی از گزینه‌های یک پنجره، هر کدام برچسبی کوتاه درون کروشه، که وقتی روشن است برجسته می‌شود و با یک کلیک
تغییر وضعیت می‌دهد، همان‌طور که گزینه‌های ویرایشگر و نمایشگر روی قاب پایینشان هستند: `═[↩]═[¶]═`. هر مورد یک
فرمان است: برجسته بودنش پاسخ `checks` فرمان است و خاکستری بودنش پاسخ `enables` آن، پس نوار و منوها هرگز با هم
ناسازگار نمی‌شوند.

![پنجره‌ای با یک نوار گزینه‌ها روی قاب پایینش، Wrap روشن و Hidden خاموش](../../en/widgets/shots/option-strip.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

موردها `OptionItem` هستند که برچسب‌هایشان فراخواندنی (callable) است، پس از نیمهٔ دست‌نویس و پس از سازنده داده
می‌شوند: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## در Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

نوار فقط موردهایش را رسم می‌کند و چیزی میان آن‌ها نمی‌کشد، پس روی یک قاب، خط خود قاب از میانشان پیداست. رنگ‌های
چیزی را می‌گیرد که در آن قرار دارد؛ برگهٔ سبک کتابخانه قاعده‌ای ندارد که مورد روشن را از بقیه جدا کند، پس در جایی
که نوار قرار دارد یکی به آن بدهید:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (کلید پنجره) و کلیک روی `[Wrap]` یک فرمان را اجرا می‌کنند و نوار از همان پاسخ روشن می‌شود؛ لازم نیست کسی
به آن بگوید.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `items` | `()` | `OptionItem`ها، از چپ به راست. جایگزین می‌شود، هرگز در جا تغییر نمی‌کند. |
| `target` | `None` | گزینه‌ها از آنِ کیست: ویجتی که فرمان یک کلیک از آن آغاز می‌شود و `checks` و `enables` آن پاسخ می‌دهند. |
| `room` | `0` | ستون‌های موجود؛ موردهایی که از آن فراتر روند کنار گذاشته می‌شوند، نخست آخری. |
| `used_width` | محاسبه‌شده | آنچه موردهای نمایش‌داده‌شده می‌گیرند، برای اینکه `width` به آن پیوند داده شود. |

یک `OptionItem(command, label, lit=None, tooltip=None)`:

| فیلد | چیست |
|---|---|
| `command` | فرمانی که کلیک اجرا می‌کند، یک کلاس یا یک نمونه. |
| `label` | یک فراخواندنی که متن میان کروشه‌ها را می‌دهد؛ `""` مورد را فعلاً کنار می‌گذارد. |
| `lit` | یک فراخواندنی که `checks` فرمان را نادیده می‌گیرد: روشن برای یک مقدار به جای یک کلید روشن/خاموش. |
| `tooltip` | یک فراخواندنی که می‌گوید مورد چیست؛ کلیدی که به فرمانش بسته شده پس از آن افزوده می‌شود. |

`option_label(word, (unicode, nerd), glyphs)` نمادی را برمی‌گزیند که سطح نویسه‌نگاره‌های پایانه بتواند رسم کند،
وگرنه خود واژه را. بخش `::item` حالت‌های `:checked` (روشن) و `:disabled` (فرمانش نمی‌تواند اجرا شود) را می‌گیرد.

## همچنین ببینید

- [`OptionStrip` در مرجع کتابخانه](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md)، که این نوار معمولاً روی قاب آن قرار دارد
- [رویدادها، فرمان‌ها و کلیدها](../05-events-commands-keys.md) برای `checks` و `enables`
