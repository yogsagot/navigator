<!-- source: 0c7682ce2495 -->
# OptionStrip

کسی ونڈو کے اختیارات کی ایک قطار، ہر ایک بریکٹ میں ایک مختصر لیبل، آن ہونے پر روشن اور کلک سے بدلنے والا، جیسے ایڈیٹر اور ناظر کے اختیارات ان کے نچلے فریم پر ہوتے ہیں: `═[↩]═[¶]═`۔ ہر آئٹم ایک کمانڈ ہے: آیا یہ روشن ہے، یہ کمانڈ کا `checks` والا جواب ہے، آیا یہ مدھم (غیر فعال) ہے، اس کا `enables`، اس لیے پٹی اور مینو کبھی ایک دوسرے سے مختلف نہیں ہو سکتے۔

![ایک ونڈو جس کے نچلے فریم پر اختیارات کی پٹی ہے، Wrap روشن ہے اور Hidden نہیں](../../en/widgets/shots/option-strip.svg)

## مارک اپ میں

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

آئٹمز `OptionItem` ہیں، جن کے لیبل callables ہیں، اس لیے وہ ہاتھ سے لکھے گئے نصف سے، کنسٹرکٹر کے بعد، دیے جاتے ہیں: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`۔

## Python میں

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

پٹی صرف اپنے آئٹمز ڈرا کرتی ہے، ان کے درمیان کچھ نہیں، اس لیے فریم پر فریم کی اپنی لکیر نظر آتی رہتی ہے۔ یہ اسی چیز کے رنگ لیتی ہے جس میں یہ رکھی ہو؛ لائبریری کی شیٹ میں کوئی اصول نہیں جو روشن آئٹم کو باقیوں سے الگ کرے، اس لیے جہاں یہ رکھی ہو وہاں اسے ایک اصول دیں:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (ونڈو کی کلید) اور `[Wrap]` پر کلک ایک ہی کمانڈ چلاتے ہیں، اور پٹی اسی جواب سے روشن ہوتی ہے؛ کسی کو اسے بتانا نہیں پڑتا۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `items` | `()` | `OptionItem`، بائیں سے دائیں۔ پوری بدلی جاتی ہے، کبھی اپنی جگہ پر تبدیل نہیں کی جاتی۔ |
| `target` | `None` | یہ اختیارات کس کے ہیں: وہ ویجٹ جہاں سے کلک کی کمانڈ شروع ہوتی ہے، اور جس کے `checks` اور `enables` جواب دیتے ہیں۔ |
| `room` | `0` | دستیاب کالم؛ جو آئٹمز اس سے آگے نکل جائیں وہ چھوڑ دیے جاتے ہیں، آخری والا پہلے۔ |
| `used_width` | کمپیوٹڈ | دکھائے گئے آئٹمز کتنی جگہ لیتے ہیں، تاکہ `width` اس سے بائنڈ کی جا سکے۔ |

ایک `OptionItem(command, label, lit=None, tooltip=None)`:

| فیلڈ | یہ کیا ہے |
|---|---|
| `command` | وہ کمانڈ جو کلک چلاتا ہے، ایک کلاس یا ایک انسٹینس۔ |
| `label` | بریکٹوں کے درمیان کا متن دینے والا callable؛ `""` آئٹم کو فی الحال چھوڑ دیتا ہے۔ |
| `lit` | کمانڈ کے `checks` کو اوور رائیڈ کرنے والا callable: سوئچ کے بجائے کسی ویلیو کے لیے روشن۔ |
| `tooltip` | آئٹم کیا ہے، یہ دینے والا callable؛ اس کی کمانڈ سے بندھی کلید اس کے بعد جوڑی جاتی ہے۔ |

`option_label(word, (unicode, nerd), glyphs)` ایسی علامت چنتا ہے جو ٹرمینل کا گلف درجہ ڈرا کر سکے، ورنہ لفظ۔ `::item` حصہ `:checked` (آن) اور `:disabled` (اس کی کمانڈ نہیں چل سکتی) حالتیں لیتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `OptionStrip`](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md)، جس کے فریم پر یہ عموماً رکھی ہوتی ہے
- `checks` اور `enables` کے لیے [ایونٹس، کمانڈز اور کلیدیں](../05-events-commands-keys.md)
