<!-- source: 2dc25dfcc489 -->
# PopupMenu

নিজে থেকে, যেকোনো জায়গায় খোলা একটি মেনু বক্স, যা বাছাই করা এন্ট্রি দিয়ে উত্তর দেয়: Turbo Vision-এর `TMenuPopup`, যা DOS Navigator প্যানেলের ওপর ড্রাইভের অক্ষরগুলো দেখাতে চালাত। এটি ডায়ালগের মতোই চলে: `execute()` বাছাই করা `MenuItem` ফেরত দেয়, অথবা Esc-এর জন্য None।

!["Go to" শিরোনামের একটি পপআপ, পাশে এর Recent সাবমেনু খোলা](../../en/widgets/shots/popup-menu.svg)

এর এন্ট্রিগুলোর কোনো কমান্ড লাগে না: পপআপ আইটেমটি দিয়ে উত্তর দেয়, আর যে ডেকেছে সে সেই অনুযায়ী কাজ করে। যে আইটেম কোনো কমান্ডের নাম দেয়, কিছুই সেটি চালাতে না পারলে আইটেমটি ধূসর থাকে।

## মার্কআপে

এন্ট্রিগুলো হলো একটি `SubMenu`, অন্য যেকোনো মেনুর মতো ঘোষিত; পপআপটি Python থেকে বানানো ও চালানো হয়:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## Python-এ

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

হ্যান্ডলার যে টাস্ক শুরু করে সেখান থেকে এটি চালান, কখনো হ্যান্ডলারের ভেতরে await করে নয়, এবং উত্তরটি পড়ুন:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## প্রপার্টি

সবই কনস্ট্রাক্টরের: `PopupMenu(menu, x, y, *, ...)`।

| আর্গুমেন্ট | ডিফল্ট | বিবরণ |
|---|---|---|
| `menu` | একটি খালি `SubMenu` | এন্ট্রিগুলো। |
| `x`, `y` | `0`, `0` | স্ক্রিনে বক্সের ওপর-বাঁ কোণ; না আঁটলে স্ক্রিনের ভেতরে ফিরিয়ে আনা হয়। |
| `current` | `-1` | খোলার সময় বাছাই করা এন্ট্রি; -1 হলে প্রথম যেটি বাছাই করা যায়। |
| `title`, `footer` | `""` | বক্সের ওপরের ও নিচের ফ্রেমে ক্যাপশন। |
| `behind` | `None` | যে উইজেটের দৃষ্টিকোণ ঠিক করে একটি এন্ট্রির কমান্ড সক্রিয় কি না। |
| `keys` | `()` | যে কীগুলো বাছাই করা এন্ট্রিতে বক্স বন্ধ করে; কোনটি, তা `pressed` বলে, আর কোথায়, তা `selected`। |
| `buttons` | `("left",)` | যে মাউস বোতামগুলো বাছাই করে; একটি প্রসঙ্গ মেনু `"right"` যোগ করে। |
| `submenu` | `None` | `(index, current)`: প্রথম বক্সের যে সাবমেনু সঙ্গে সঙ্গে খুলবে, এবং তার যে এন্ট্রি বাছাই হবে। |
| `hints` | `()` | এটি খোলা থাকার সময় কী বার যা বলে, `(label, caption)` জোড়া হিসেবে। |
| `help_topic` | `""` | বাছাই করা এন্ট্রি কোনো বিষয়ের নাম না দিলে F1 যা দেখায়। |

বন্ধ হওয়ার পরে `selected` হলো যে এন্ট্রি বাছাই করা ছিল তার সূচক, আর `pressed` হলো `keys`-এর যে কী এটি বন্ধ করেছে, অথবা None। স্ক্রিনের চেয়ে উঁচু বক্স স্ক্রিনের মাপে কাটা হয় এবং স্ক্রল করে।

## কী

| কী | কাজ |
|---|---|
| Up, Down, Home, End | সরে, বিভাজক লাইন বাদ দিয়ে এবং শেষ থেকে ঘুরে শুরুতে এসে |
| PgUp, PgDn | বক্সের উচ্চতা পরিমাণ, যখন এটি স্ক্রল করে |
| Enter, চিহ্নিত অক্ষর | বাছাই করে; সাবমেনু তার এন্ট্রির পাশে খোলে |
| Right, Left | বাছাই করা সাবমেনু খোলে; ওপরের বক্সটি বন্ধ করে |
| Esc | ওপরের বক্সটি বন্ধ করে; শেষটি None উত্তর দেয় |
| F1 | সাহায্য: বাছাই করা এন্ট্রির `help_topic` |

একটি ক্লিক যার ওপর ছাড়া হয় তা বাছাই করে; সব বক্সের বাইরে চাপলে পপআপ বন্ধ হয়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `PopupMenu`](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [উইন্ডো ও মেনু](../10-windows-and-menus.md)
