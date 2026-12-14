<!-- source: ca7062c22550 -->
# MenuBox

একটি খোলা মেনু: এন্ট্রির একটি ফ্রেমে ঘেরা কলাম, যার একটি বাছাই করা, Turbo Vision-এর `TMenuBox.Draw` যেভাবে আঁকে সেভাবেই আঁকা। একটি [MenuBar](menu-bar.md) তার ক্যাপশনের নিচে একটি নামায় এবং একটি [PopupMenu](popup-menu.md) যেকোনো জায়গায় একটি খোলে; `MenuBox` হলো তারা যা আঁকে, এবং এর নিজের কোনো কী নেই।

!["Edit" শিরোনামের একটি মেনু বক্স, দ্বিতীয় এন্ট্রি বাছাই করা ও একটি ধূসর](../../en/widgets/shots/menu-box.svg)

অ্যাপ্লিকেশন কদাচিৎ নিজে একটি বক্স বানায়: সে [SubMenu](menu-bar.md#submenu-menuitem-ও-menuline) লেখে এবং একটি বার বা পপআপকে তা খুলতে দেয়। কীবোর্ড নেয় না এমন একটি মেনু আঁকতে, যেমন একটি প্রিভিউ, সরাসরি একটি বানান।

## মার্কআপে

একটি বক্স যা দেখায় তা হলো একটি `SubMenu`-এর এন্ট্রি; বক্সটি নিজে বানায় যে এটি খোলে সে:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## Python-এ

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` হলো *menu*-র জন্য একটি বক্সের নেওয়া `(width, height)`: সবচেয়ে চওড়া এন্ট্রি যোগ ছয়, এর কী ও দুটি স্পেস, কখনো দশের কম নয়; প্রতি এন্ট্রিতে একটি সারি এবং ফ্রেমের জন্য দুটি। এর চেয়ে খাটো করে খোলা বক্স স্ক্রল করে, যেখানে এন্ট্রি লুকানো সেখানে ফ্রেমে `▲` ও `▼` থাকে।

## প্রপার্টি

| নাম | ডিফল্ট | বিবরণ |
|---|---|---|
| `menu` | `None` | দেখানো `SubMenu`; কনস্ট্রাক্টরের প্রথম আর্গুমেন্ট। |
| `current` | `-1` | বাছাই করা এন্ট্রি, `entries()`-এর একটি সূচক; কোনোটি না হলে -1। |
| `title` | `""` | ওপরের ফ্রেমের মাঝখানে একটি ক্যাপশন; বক্সটি একে ধরতে চওড়া হয়। |
| `footer` | `""` | নিচের ফ্রেমের মাঝখানে একটি ক্যাপশন। |
| `behind` | `None` | যে উইজেটের দৃষ্টিকোণ ঠিক করে কোন এন্ট্রিগুলো সক্রিয়। |
| `shadow` | `True` | এটি Turbo Vision-এর ছায়া ফেলে। |

একটি এন্ট্রি ধূসর হয় যখন সেটি `disabled` বা `behind` থেকে কিছুই তার কমান্ড চালাতে পারে না; চালু থাকা একটি টগলে `√` টিক থাকে। স্টাইলশিটের জন্য এর অংশ: `MenuBox::item` ও `MenuBox::hotkey`, প্রতিটি `:selected` ও `:disabled` সহ।

## কী

কিছুই না: যে বার বা পপআপ একে খুলেছে, সেটিই `current` সরায় ও বাছাই করে। `step(delta)`, `move(delta)` ও `page(delta)` দিয়ে তারা একে সরায়, বিভাজক লাইনগুলো বাদ দিয়ে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `MenuBox`](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [উইন্ডো ও মেনু](../10-windows-and-menus.md)
