<!-- source: f217fd9d443a -->
# WindowStrip

একটি [Desktop](desktop.md)-এর উইন্ডোগুলো এক লাইনে, নম্বর অনুযায়ী, সবার ওপরেরটি চিহ্নিত; একটিতে ক্লিক করলে সেটি সামনে আসে, আর চাকা ঘোরালে একটির পর একটিতে যাওয়া যায়। Navigator এটি তার মেনু বারের ডান প্রান্তে রাখে। দুটির কম উইন্ডো থাকলে এটি কিছুই আঁকে না, কারণ একটিমাত্র উইন্ডো কখনো চোখের আড়ালে থাকে না।

![তিনটি উইন্ডোর ওপরে একটি মেনু বার, যার ডান প্রান্তে উইন্ডো স্ট্রিপ](../../en/widgets/shots/window-strip.svg)

## মার্কআপে

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

স্ট্রিপটি বারের পরে আসে, যাতে এটি বারের ওপরে আঁকা হয়।

## Python-এ

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `desktop` | `None` | যে ডেস্কটপের উইন্ডোগুলোর তালিকা দেখানো হয়। |
| `labels` | `False` | একটি চিপ তার নম্বরের পরে উইন্ডোর `short_name()` বহন করে কি না। |
| `align` | `"left"` | চিপগুলো এর প্রস্থের কোন প্রান্ত ঘেঁষে থাকে: `"left"` বা `"right"`। |

প্রস্থের তুলনায় বেশি লম্বা নামগুলো সমানভাবে ছাঁটা হয়, কেবল নম্বর পর্যন্ত; তারপরও যা ধরে না তা শেষে `+3`-এর মতো করে গোনা হয়। একটি চিপের টুলটিপ হলো তার উইন্ডোর পুরো নাম এবং যে কী সেটিকে সামনে আনে।

স্টাইলশিটের জন্য এর অংশগুলো: `WindowStrip::chip` ও `WindowStrip::number`, প্রতিটিতে সবার ওপরের উইন্ডোর জন্য `:selected`।

## ইভেন্ট ও কী

এটি কোনো কী নেয় না। একটি চিপে ক্লিক করলে সেই উইন্ডো সক্রিয় হয়; স্ট্রিপের ওপর চাকা ঘোরালে পরের বা আগের নম্বরটি সামনে আসে, শেষটি থেকে ঘুরে প্রথমটিতে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `WindowStrip`](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [উইন্ডো ও মেনু](../10-windows-and-menus.md)
