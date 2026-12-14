<!-- source: 7ab097e11283 -->
# Window

একটি [Desktop](desktop.md)-এর ওপর ফ্রেমে ঘেরা একটি উইন্ডো, যা ব্যবহারকারী টেনে সরাতে, আকার বদলাতে, জুম করতে ও বন্ধ করতে পারেন: Turbo Vision-এর `TWindow`। উইন্ডোগুলো একে অপরের ওপর পড়ে; সবার ওপরেরটি সক্রিয় এবং কীবোর্ড তার কাছে।

![একটি তালিকা ধরে রাখা "Bookmarks" শিরোনামের একটি উইন্ডো](../../en/widgets/shots/window.svg)

## মার্কআপে

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

আয়তক্ষেত্রটি হলো অবস্থা (state): টেনে সরানো, আকার বদলানো ও জুম `x`, `y`, `width` ও `height`-এ মান বসায়, তাই এগুলোকে `=` দিয়ে শুরুর মান দিন, কখনো বাইন্ডিং নয়।

## Python-এ

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

একটি উইন্ডো দেখানো হয় একটি ডেস্কটপে খুলে, যা এটিকে একটি নম্বর দেয়, সবার ওপরে রাখে এবং কীবোর্ড দেয়:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `title` | `""` | ওপরের কিনারায় মাঝখানে দেখানো হয়। |
| `number` | `0` | Win+1 .. Win+9 ও উইন্ডো স্ট্রিপে এর জায়গা; ডেস্কটপ এটি দেয়। |
| `closable` | `True` | `[■]` আইকনটি আঁকা হয় কি না এবং এটিকে বন্ধ করে কি না। |
| `zoomable` | `True` | `[↑]` আইকনটি আঁকা হয় কি না, এবং শিরোনামে ডাবল-ক্লিক জুম করে কি না। |
| `resizable` | `True` | নিচের ডান কোণটি আকার বদলানোর হাতল কি না। |
| `tileable` | `True` | *উইন্ডো > টাইল* ও *ক্যাসকেড* এটিকে সাজায় কি না। |
| `min_width`, `min_height` | `16`, `6` | আকার বদলে এটিকে সবচেয়ে যত ছোট করা যায়। |
| `zoomed` | `False` | পুরো ডেস্কটপ ভরে আছে কি না; `toggle_zoom()` দিয়ে টগল হয়, কখনো বাইন্ড করা হয় না। |
| `first_focus` | `None` | এটি সক্রিয় হলেই কীবোর্ড যে কন্ট্রোলে যায়। |
| `local_menu` | `None` | এর ওপর একটি ডান-ক্লিক বা Shift+F10 যে মেনু খোলে; দেখুন [ContextMenu](context-menu.md)। |
| `help_topic` | `""` | এটি সক্রিয় থাকাকালীন F1 যা দেখায়। |

হারানোর মতো কিছু আছে এমন উইন্ডো `must_ask()` থেকে `True` ফেরত দেয় এবং `ask_to_close()`-এ জিজ্ঞেস করে; বন্ধ করার আইকন, Ctrl+F4, *সব বন্ধ* ও প্রস্থান এগুলোর মধ্য দিয়ে যায়।

## কী

ডেস্কটপের কীগুলো সক্রিয় উইন্ডোর ওপর কাজ করে:

| কী | কাজ |
|---|---|
| Ctrl+F5 | আকার ও অবস্থান: তীর-কী সরায়, Shift+তীর আকার বদলায়, Enter রাখে, Esc ফিরিয়ে দেয় |
| Alt+Z | জুম, বা আগের অবস্থায় ফেরা |
| F9, Shift+F9 | পরের বা আগের উইন্ডো |
| Ctrl+F4 | বন্ধ |
| Alt+0 | উইন্ডোর তালিকা ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | সেই নম্বরের উইন্ডো |

শিরোনাম টেনে ধরলে এটি সরে, হাতল টেনে ধরলে আকার বদলায়, `[■]`-এ ক্লিক এটিকে বন্ধ করে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Window`](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [উইন্ডো ও মেনু](../10-windows-and-menus.md)
