<!-- source: ca34f140d756 -->
# MenuBar

স্ক্রিনের ওপর দিয়ে চলা মেনুর সারি: Turbo Vision-এর `TMenuBar`। F10 বা Alt+অক্ষর একটি মেনু নামায়। এর মেনুগুলো হলো [SubMenu](#submenu-menuitem-ও-menuline); প্রতিটিতে থাকে আইটেম, বিভাজক এবং আরও সাবমেনু।

![File মেনু নামানো একটি মেনু বার](../../en/widgets/shots/menu-bar.svg)

## মার্কআপে

মেনু লেখা হয় একটি ট্রি হিসেবে। ইনলাইন রূপ প্রতিটি এন্ট্রিকে এক লাইনে রাখে:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

প্রতিটি সাবমেনুকে একটি `id` দিন: Python এভাবেই একে খুঁজে পায় (`main_menu.window`)। File-এর আইটেমগুলো এখনো কোনো কমান্ডের নাম দেয় না, তাই ধূসর দেখায়: প্রত্যেককে এমন একটি কমান্ডের `command=` দিন যা আপনার অ্যাপ্লিকেশন সামলায়, যেমনটা নিচের Python উদাহরণে করা হয়েছে।

## Python-এ

`MenuBar` ও `SubMenu` মেনু বানানো ও বদলানোর একই মেথডগুলো ভাগ করে নেয়। একটি নোঙর (`before=`, `after=`) হলো একটি এন্ট্রি, টিল্ড ছাড়া তার ইংরেজি ক্যাপশন, অথবা একটি কমান্ড।

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

একটি আইটেম ততক্ষণ সক্রিয় থাকে, যতক্ষণ অ্যাপ্লিকেশনের কিছু একটা তার কমান্ড চালাতে পারে: একটি `commands:` ব্লক, অথবা ফোকাসে থাকা উইজেট বা তার কোনো প্যারেন্টে একটি `on_<command>` হ্যান্ডলার।

অ্যাপ্লিকেশন চলাকালীন এন্ট্রিগুলো বদলানো যায়:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem ও MenuLine

| উইজেট | বিবরণ | এর লাইনগুলো |
|---|---|---|
| `SubMenu` | একটি মেনু বক্স, বারে বা অন্য মেনুর ভেতরে | `text`, `id`, `tooltip`, `help_topic`; কোনো উইন্ডো একে বারে যোগ করলে `after`/`before` |
| `MenuItem` | একটি কমান্ড চাওয়া একটি এন্ট্রি | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | একটি বিভাজক | কিছুই না |

- যে আইটেমের কমান্ড এই মুহূর্তে কিছুই চালাতে পারে না, সেটি ধূসর থাকে; `command` ছাড়া আইটেম মেনু বারে সবসময় ধূসর থাকে (একটি [PopupMenu](popup-menu.md) বরং এর উত্তর দেয়)।
- `key` শুধু তখনই দেখানো হয়, যখন কোনো কী টেবিল কমান্ডটি বাইন্ড করে না; বাইন্ড করা কী বাইন্ডিং থেকে পড়া হয়।
- আইটেমের পাশে ✓ হলো কমান্ডের `checks()`; `ticked: True` যাই হোক না কেন টিক দেয়।

## কী

| কী | কাজ |
|---|---|
| F10 | প্রথম মেনুটি নামায় |
| Alt+অক্ষর | যে মেনুর ক্যাপশন সেই অক্ষরটি চিহ্নিত করে, সেটি নামায় |
| Left, Right | পাশের মেনু |
| Up, Down, Home, End | খোলা মেনুর ভেতরে সরে |
| Enter, অক্ষর | হাইলাইট করা বা চিহ্নিত আইটেমটি চালায় |
| Esc | মেনু বন্ধ করে |

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `MenuBar`](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [উইন্ডো ও মেনু](../10-windows-and-menus.md)
