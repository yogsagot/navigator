<!-- source: 1c0cf3dcafd1 -->
# Desktop

যে স্তরে উইন্ডোগুলো থাকে: Turbo Vision-এর `TDeskTop`, তবে তার পটভূমি ছাড়া। এটি উইন্ডোগুলোর ক্রম রাখে (সবার ওপরেরটির কাছে কীবোর্ড থাকে), সেগুলোকে 1 থেকে 9 পর্যন্ত নম্বর দেয়, এবং উইন্ডোর কমান্ডগুলো চালায়: জুম, পরেরটি, বন্ধ, টাইল, ক্যাসকেড, তালিকা। ডেস্কটপ নিজে কিছুই আঁকে না, তাই এর পেছনে যা আছে তা উইন্ডোগুলোর ফাঁকে দেখা যায়; এখানে সেটি DOS Navigator-এর ডেস্কটপের নকশা।

![একটি ডেস্কটপে পরস্পরের ওপর পড়া দুটি উইন্ডো, দ্বিতীয়টি ওপরে ও সক্রিয়](../../en/widgets/shots/desktop.svg)

## মার্কআপে

ডেস্কটপের চাইল্ড হিসেবে ঘোষিত উইন্ডোগুলো শুরু থেকেই এতে থাকে, ক্রম অনুযায়ী নম্বর পায়; শেষটি থাকে সবার ওপরে। এদের আয়তক্ষেত্র ব্যবহারকারী বদলায় এমন অবস্থা, তাই সেগুলো `=` দিয়ে দেওয়া হয়, কখনো বাইন্ড করা হয় না।

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

ডেস্কটপটিকে সেখানে বসান যেখানে উইন্ডোগুলো যেতে পারে, সাধারণত মেনু বার ও কী বারের মাঝের অংশ জুড়ে; এর আকার বাইন্ড করে যে এটিকে বসায় সে, আর এটি ছোট হলে প্রতিটি উইন্ডোকে আবার এর ওপর টেনে আনা হয়।

## Python-এ

`open()` একটি উইন্ডো সবার ওপরে যোগ করে, তাকে নম্বর দেয় এবং কীবোর্ড দেয়:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

তারপর, অ্যাপ্লিকেশন চলার সময়:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## প্রপার্টি ও মেথড

| নাম | বিবরণ |
|---|---|
| `active_window` | সবার ওপরের উইন্ডো, যার কাছে কীবোর্ড আছে; ফাঁকা ডেস্কটপে `None`। রিঅ্যাক্টিভ। |
| `open_windows` | উইন্ডোগুলো, যে ক্রমে এসেছে, একটি tuple যা কোনো উইন্ডো খুললে বা বন্ধ হলে বদলে দেওয়া হয়। রিঅ্যাক্টিভ: তালিকা দেখাতে এর সঙ্গে বাইন্ড করুন। |
| `open(window)` | একটি উইন্ডো সবার ওপরে রাখা, নম্বর দেওয়া এবং কীবোর্ড দেওয়া। |
| `activate(window)` | একটি উইন্ডো ওপরে তোলা এবং শেষবার যে কন্ট্রোলের কাছে এর কীবোর্ড ছিল তাকে তা ফিরিয়ে দেওয়া। |
| `close_window(window)` | একটি উইন্ডো সরিয়ে নেওয়া; পরেরটি সক্রিয় হয় এবং নম্বরগুলো ফাঁক বুজিয়ে নেয়। |
| `windows()` | উইন্ডোগুলো, নিচ থেকে ওপরে। |
| `window_numbered(n)` | *n* নম্বরের উইন্ডো, যদি থাকে। |
| `next_window()`, `previous_window()` | পরের বা আগের উইন্ডো সক্রিয় করা। |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator-এর *উইন্ডো > টাইল*, *ক্যাসকেড* ও *সব বন্ধ*। |

## ইভেন্ট ও কী

| ইভেন্ট | কখন |
|---|---|
| `OpenedEvent` | অ্যাপ্লিকেশন চলার সময় একটি উইন্ডো খোলা হয়েছে। |
| `EmptiedEvent` | শেষ উইন্ডোটি বন্ধ করা হয়েছে। |

| কী | কাজ |
|---|---|
| Ctrl+F5 | সক্রিয় উইন্ডোর আকার বদলানো বা সরানো |
| Alt+Z | সক্রিয় উইন্ডো জুম করা |
| F9, Shift+F9 | পরের বা আগের উইন্ডো |
| Ctrl+F4 | সক্রিয় উইন্ডো বন্ধ করা |
| Alt+0, Win+0 | উইন্ডোর তালিকা |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | সেই নম্বরের উইন্ডো |

কীগুলো ডেস্কটপে পৌঁছায় সক্রিয় উইন্ডোর নিজের চাইল্ডদের পরে, তাই একটি উইন্ডো কোনো কী নিজের জন্য নিয়ে নিতে পারে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Desktop`](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [উইন্ডো ও মেনু](../10-windows-and-menus.md)
