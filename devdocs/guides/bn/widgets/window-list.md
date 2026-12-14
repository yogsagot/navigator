<!-- source: 4d80a046ef86 -->
# WindowList

এমন একটি তালিকা, যার সারিগুলো উইন্ডো: DOS Navigator-এর `TWindowList`, [উইন্ডো ব্যবস্থাপক](window-manager-dialog.md)-এর ভেতরের তালিকা। প্রতিটি সারি হলো উইন্ডোর নম্বর ও তার `list_name()`; কার্সর থাকে যে উইন্ডোর ওপর কাজ হবে তাতে, তাই পাশাপাশি তাল মিলিয়ে চলা কোনো আলাদা তালিকা রাখতে হয় না।

![একটি ডায়ালগে তিনটি উইন্ডোর তালিকা, প্রতিটি তার নম্বরসহ](../../en/widgets/shots/window-list.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

তালিকাটি Python থেকে ভরা হয়: `dialog.windows.show(desktop.windows())`।

## Python-এ

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` সেগুলোর তালিকা বানায়, প্রতিটি নতুন উইন্ডোকে একবার তার `list_name()` জিজ্ঞেস করে; যে উইন্ডোর নাম খালি, সেটি বাদ পড়ে। `selected` হলো কার্সরের নিচের উইন্ডো।

## প্রপার্টি

`WindowList` একটি [ListViewer](list-viewer.md); এর `items` হলো উইন্ডোগুলো।

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `items` | `[]` | তালিকাভুক্ত উইন্ডোগুলো; `show()` দিয়ে সেট করা হয়। |
| `cursor` | `0` | কার্সর যে সারিতে আছে। |
| `selected` | | কার্সরের নিচের উইন্ডো, বা None। |

## ইভেন্ট ও কী

| কী | কাজ |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | কার্সর সরায় |
| Enter, একটি ডাবল-ক্লিক | `ChosenEvent` পাঠায় (emit), যার `node` উইন্ডোটি |
| 1 .. 9 | সেই নম্বরের উইন্ডোটি সরাসরি বাছে |

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `WindowList`](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [উইন্ডো ও মেনু](../10-windows-and-menus.md)
