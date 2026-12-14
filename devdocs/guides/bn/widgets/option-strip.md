<!-- source: 0c7682ce2495 -->
# OptionStrip

একটি উইন্ডোর বিকল্পগুলোর একটি সারি, প্রতিটি বন্ধনীর মধ্যে একটি ছোট লেবেল, চালু থাকলে উজ্জ্বল এবং একটি ক্লিকে বদলানো যায়, যেমন সম্পাদক ও দর্শকের নিচের ফ্রেমে থাকে: `═[↩]═[¶]═`। প্রতিটি আইটেম একটি কমান্ড: এটি উজ্জ্বল কি না তা কমান্ডের `checks`-এর উত্তর, ধূসর কি না তা তার `enables`-এর, তাই স্ট্রিপ ও মেনু কখনো ভিন্ন কথা বলতে পারে না।

![নিচের ফ্রেমে একটি অপশন স্ট্রিপসহ একটি উইন্ডো, Wrap উজ্জ্বল এবং Hidden নয়](../../en/widgets/shots/option-strip.svg)

## মার্কআপে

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

আইটেমগুলো হলো `OptionItem`, যাদের লেবেল কলেবল, তাই সেগুলো হাতে লেখা অংশ থেকে, কনস্ট্রাক্টরের পরে দেওয়া হয়: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`।

## Python-এ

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

স্ট্রিপটি কেবল তার আইটেমগুলো আঁকে, তাদের মাঝে কিছু নয়, তাই একটি ফ্রেমের ওপর ফ্রেমের নিজস্ব রেখা ভেতর দিয়ে দেখা যায়। এটি যার ভেতরে বসে তার রং নেয়; লাইব্রেরির শিটে উজ্জ্বল আইটেমকে বাকিগুলো থেকে আলাদা করার কোনো নিয়ম নেই, তাই যেখানে এটি বসে সেখানে একটি নিয়ম দিন:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (উইন্ডোর কী) ও `[Wrap]`-এ একটি ক্লিক একই কমান্ড চালায়, এবং স্ট্রিপটি একই উত্তর থেকে উজ্জ্বল হয়; একে কিছু বলতে হয় না।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `items` | `()` | `OptionItem`-গুলো, বাঁ থেকে ডানে। বদলে দেওয়া হয়, কখনো জায়গায় পরিবর্তন করা হয় না। |
| `target` | `None` | এগুলো কার বিকল্প: যে উইজেট থেকে একটি ক্লিকের কমান্ড শুরু হয়, এবং যার `checks` ও `enables` উত্তর দেয়। |
| `room` | `0` | কতগুলো কলাম আছে; যে আইটেমগুলো এর বাইরে চলে যেত সেগুলো বাদ পড়ে, শেষেরটি আগে। |
| `used_width` | গণিত | দেখানো আইটেমগুলো যতটা জায়গা নেয়, `width` এর সাথে বাইন্ড করার জন্য। |

একটি `OptionItem(command, label, lit=None, tooltip=None)`:

| ফিল্ড | বিবরণ |
|---|---|
| `command` | একটি ক্লিক যে কমান্ড চালায়, একটি ক্লাস বা একটি ইনস্ট্যান্স। |
| `label` | বন্ধনীর মধ্যের লেখা দেয় এমন একটি কলেবল; `""` আইটেমটিকে আপাতত বাদ দেয়। |
| `lit` | কমান্ডের `checks`-কে ওভাররাইড করা একটি কলেবল: একটি সুইচের বদলে একটি মানের জন্য উজ্জ্বল। |
| `tooltip` | আইটেমটি কী তা দেয় এমন একটি কলেবল; এর কমান্ডে বাঁধা কী এর পরে যোগ হয়। |

`option_label(word, (unicode, nerd), glyphs)` টার্মিনালের গ্লিফ স্তর যে প্রতীক আঁকতে পারে তা বাছে, নইলে শব্দটি। `::item` অংশ `:checked` (চালু) ও `:disabled` (এর কমান্ড চলতে পারে না) অবস্থাগুলো নেয়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `OptionStrip`](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), যার ফ্রেমে এটি সাধারণত বসে
- `checks` ও `enables`-এর জন্য [ইভেন্ট, কমান্ড ও কী](../05-events-commands-keys.md)
