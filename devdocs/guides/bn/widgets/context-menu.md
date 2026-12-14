<!-- source: cb0792a55b81 -->
# ContextMenu

একটি উইজেটের নিজস্ব মেনু, ব্যবহারকারী যেখানে এর দিকে নির্দেশ করেন সেখানে খোলে: একটি ডান-ক্লিক, Menu কী বা Shift+F10। এটি মূল থেকে একটি বিচ্যুতি: DOS Navigator ও Turbo Vision-এ এমন কিছু ছিল না। দুটি অংশ: `ContextMenu`, একটি [SubMenu](menu-bar.md#submenu-menuitem-ও-menuline), যা যে উইজেটের সেটির চাইল্ড হিসেবে ঘোষিত হয় এবং কখনো মেনু বারে যোগ দেয় না; আর `ContextMenuHost`, সেই মিক্সিন যা এটিকে একটি [PopupMenu](popup-menu.md)-তে খোলে এবং বাছাই করা কমান্ডটি হোস্ট থেকে চালায়।

![একটি উইন্ডোতে একটি তালিকা, যার একটি সারির ওপর প্রসঙ্গ মেনু খোলা](../../en/widgets/shots/context-menu.svg)

## মার্কআপে

একটি [Window](window.md)-এর কোনো মিক্সিন লাগে না: এর `local_menu`-ই সেই মেনু যা এটি খোলে। সেখানে একটি `ContextMenu` চাইল্ডের নাম দিন, বা মেনু বারও দেখায় এমন একটি `SubMenu`-এর, যাতে দুটি একই তালিকা হয়:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

একটি [InputLine](input-line.md)-এর নিজেরই *কাটুন*, *কপি*, *পেস্ট*, *মুছে ফেলুন* ও *সব নির্বাচন* আছে।

## Python-এ

অন্য যেকোনো উইজেট `ContextMenuHost` মিশিয়ে নেয় এবং একটি `ContextMenu` চাইল্ড রাখে:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

বাছাই করা কমান্ডটি হোস্ট থেকে চলে, কীবোর্ড যার কাছে ছিল তার থেকে নয়, তাই হোস্টের `on_*` হ্যান্ডলার ও `commands:` এর জবাব দেয়।

## হুকগুলো

একটি হোস্ট এগুলো ওভাররাইড করতে পারে; প্রতিটির একটি ডিফল্ট আছে।

| মেথড | ডিফল্ট | বিবরণ |
|---|---|---|
| `context_menu()` | প্রথম দৃশ্যমান `ContextMenu` চাইল্ড | এখন দেখানোর মেনু, বা কোনোটি না হলে None। পয়েন্টারের নিচে কী আছে তার ওপর নির্ভর করে মেনু বানাতে ওভাররাইড করুন। |
| `prepare_context(x, y)` | কিছুই না | বক্স খোলার আগে হোস্টের নিজস্ব কার্সর ক্লিকের জায়গায় সরায়। |
| `context_point()` | ক্যারেটের নিচে, নইলে `(1, 1)` | কীবোর্ড বক্সটি কোথায় খোলে। |
| `context_focus` | `True` | মেনু খুললে হোস্ট কীবোর্ড পায় কি না। |

যে হোস্ট ডান বোতামকে অন্য অর্থ দেয়, সেটি ক্লিকের জন্য `context_menu()` থেকে None ফেরত দেয়।

অন্য কোড `contribute(HostClass, add)` দিয়ে একটি ক্লাসের প্রতিটি হোস্টে এন্ট্রি যোগ করে, যেখানে `add(host, menu)` সেগুলো যোগ করে; বক্স বন্ধ হলে সেগুলো আবার সরিয়ে নেওয়া হয়, এবং `withdraw()` যোগ করা অংশটি ফিরিয়ে নেয়।

## কী

| কী | কাজ |
|---|---|
| ডান-ক্লিক | পয়েন্টারের জায়গায় প্রস্তুত করে, তারপর সেখানে মেনু খোলে |
| Menu, Shift+F10 | `ShowContextMenu` কমান্ড: এটিকে `context_point()`-এ খোলে |

বক্সের ভেতরে কীগুলো একটি [PopupMenu](popup-menu.md)-এর মতো, এবং ডান বোতামও বাছাই করে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `ContextMenu`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [উইন্ডো ও মেনু](../10-windows-and-menus.md)
