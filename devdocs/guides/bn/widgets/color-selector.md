<!-- source: 54ae5f94b021 -->
# ColorSelector

পিসির ষোলোটি রঙের চার-বাই-চার একটি গ্রিড, যার একটি বাছা: Turbo Vision-এর `TColorSelector`। এর সঙ্গী `ColorDisplay` বাছাই করা রঙে লেখার একটি নমুনা দেখায়। Navigator-এর *বিকল্প > রং* এগুলো দিয়েই তৈরি।

![একটি ফোরগ্রাউন্ড ও একটি ব্যাকগ্রাউন্ড রং বাছাইকারী, সঙ্গে বাছাই করা জোড়ায় লেখার একটি নমুনা](../../en/widgets/shots/color-selector.svg)

## মার্কআপে

`color` হলো `COLORS`-এ একটি সূচক, যা অ্যাট্রিবিউট বাইটের ক্রমে ষোলোটি নাম। দুটি বাছাইকারীর সঙ্গে বাইন্ড করা একটি `ColorDisplay` সেগুলো বদলালে সেগুলোকে অনুসরণ করে:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## Python-এ

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

একটি বাছাইকারী বারো কলাম (তিন কলামের চারটি ঘর) বাই চার সারি। কোনো কী বা ক্লিক যা করে তা হলো `choose(index)`; কলারের হাতে যা আছে তা ষোলোটির কোনোটি না হলে `color` হয় `-1`, আর তখন কোনো ঘর চিহ্নিত থাকে না।

## প্রপার্টি

| উইজেট | প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | `COLORS`-এ বাছাই করা রঙের সূচক, বা কোনোটি না হলে `-1`। |
| `ColorDisplay` | `sample` | `Style()` | যে স্টাইলে নমুনাটি আঁকা হয়। |
| `ColorDisplay` | `text` | `" Text "` | যা দেখানো হয়, পুরো ভিউ জুড়ে পুনরাবৃত্ত (অনূদিত)। |

রংগুলো নাম ধরে আঁকা হয়, তাই `blue` হলো টার্মিনাল, বা একটি পিন করা প্যালেট, নীল হিসেবে যা আঁকে তা-ই। একটি `ColorDisplay` কখনো কীবোর্ড নেয় না।

## কী

| কী | কাজ |
|---|---|
| Left, Right | আগের বা পরের রং, শেষে পৌঁছে আবার শুরুতে ফেরে |
| Up, Down | এক সারি ওপরে বা নিচে; কিনারা পেরোলে পরের কলামে যায়, তাই কী চেপে ধরে রাখলে প্রতিটি রং ঘুরে আসে |

একটি ক্লিক পয়েন্টারের নিচের ঘরটি বাছে; কোনো ঘরের ওপর মাউস রাখলে রঙের নাম দেখায়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `ColorSelector`](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [স্টাইলশিট](../06-stylesheets.md)
