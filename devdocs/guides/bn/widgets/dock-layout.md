<!-- source: c47ab470ac06 -->
# DockLayout

প্রান্তগুলোর গায়ে ডক করা চাইল্ড, আর মাঝখানে যা বাকি থাকে তা ভরানো। প্রতিটি চাইল্ড তার `dock` স্টাইল হিন্ট দিয়ে বলে কোথায়, আর তার `basis` দিয়ে বলে কতটা পুরু। এটি নিজে কিছুই আঁকে না; এখানে এটি একটি ডায়ালগে দুটি তালিকা ও দুই লাইন লেখা ধরে রাখে।

![একটি ডায়ালগ: ওপরে একটি লাইন ডক করা, নিচে একটি, বাঁয়ে একটি তালিকা, আর বাকিটা ভরানো একটি তালিকা](../../en/widgets/shots/dock-layout.svg)

## মার্কআপে

হিন্টগুলো চাইল্ডের `style:` ব্লকে যায়। প্রান্তের চাইল্ডরা যে ক্রমে আসে সেই ক্রমে বাকি জায়গা থেকে নিজেদের ফালি কেটে নেয়, তাই প্রথম `top` সবচেয়ে ওপরে থাকে, আর তার পরের একটি `left` তার নিচ থেকে শুরু হয়।

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Python-এ

একই হিন্টগুলো `merge_style` দিয়ে দেওয়া হয়, একটি ম্যাপিং বা একটি ঘোষণার স্ট্রিং হিসেবে:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## হিন্ট, প্রতিটি চাইল্ড থেকে পড়া

| হিন্ট | ডিফল্ট | বিবরণ |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` বা `none`। |
| `basis` | `0` | চাইল্ডের প্রান্তের দিকে তার পুরুত্ব: `top` ও `bottom`-এর জন্য সারি, `left` ও `right`-এর জন্য কলাম। |

- প্রতিটি `fill` চাইল্ড বাকি থাকা **একই** আয়তক্ষেত্র পায়, তাই কয়েকটি থাকলে সেগুলো স্তর হয়, পরেরটি আগেরটির ওপর আঁকা হয়; চাইল্ডদের মধ্যে যেখানেই আসুক, প্রতিটি প্রান্তের পরে এগুলো বসানো হয়।
- `none` চাইল্ডের জ্যামিতিতে হাত দেয় না: বাকিগুলোর ওপর ভেসে থাকা কিছুর জন্য।
- একটি লুকানো চাইল্ড কোনো ফালি পায় না, এবং অন্যরা তার জায়গা নিয়ে নেয়।

লেআউটটির নিজস্ব কোনো প্রপার্টি নেই।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `DockLayout`](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md#লেআউট)
