<!-- source: 52603f794f43 -->
# WindowManagerDialog

*উইন্ডো > তালিকা* (Alt+0): DOS Navigator-এর *উইন্ডো ব্যবস্থাপক*। এটি একটি [Desktop](desktop.md)-এর উইন্ডোগুলো, সামনেরটি আগে, একটি [WindowList](window-list.md)-এ তালিকাভুক্ত করে; OK কার্সরের নিচের উইন্ডো দিয়ে উত্তর দেয়, Close সেই উইন্ডোটি বন্ধ করে এবং কোনো উইন্ডো বাকি থাকা পর্যন্ত খোলা থাকে।

![তিনটি উইন্ডোর তালিকা দেখানো Windows Manager](../../en/widgets/shots/window-manager-dialog.svg)

ডেস্কটপ `WindowManager` কমান্ডের (Alt+0, Win+0) জন্য নিজেই এটি খোলে এবং বাছাই করা উইন্ডোটি সামনে আনে, তাই একটি অ্যাপ্লিকেশনের সাধারণত কী-টি ছাড়া আর কিছু লাগে না।

## মার্কআপে

এটি কী বলে বা এর Help বোতাম কোন সাহায্য পাতা চায় তা বদলাতে একটি ডকুমেন্ট এ থেকে উদ্ভূত হয়; হাতে লেখা অংশে তালিকাটি হলো `windows` আর বোতামগুলো `pick`, `shut`, `abandon` ও `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python-এ

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

অন্য যেকোনো ডায়ালগের মতো এটি চালান, হ্যান্ডলার যে টাস্ক শুরু করে সেখান থেকে, কখনো হ্যান্ডলারের ভেতরে await করে নয়:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## প্রপার্টি

| নাম | বিবরণ |
|---|---|
| `desktop` | যে ডেস্কটপের উইন্ডোগুলো তালিকাভুক্ত; কনস্ট্রাক্টরের আর্গুমেন্ট। |
| `windows` | [WindowList](window-list.md)। |
| `refresh()` | ডেস্কটপের দৃশ্যমান উইন্ডোগুলো আবার তালিকাভুক্ত করে, সামনেরটি আগে। |
| `accept()` | কার্সরের নিচের উইন্ডো: ডায়ালগের উত্তর। |
| `close_selected()` | কার্সরের নিচের উইন্ডো বন্ধ করে, দরকার হলে আগে জিজ্ঞেস করে। |

এটি একটি 70 বাই 14 [Dialog](dialog.md), প্রতিটি আয়তক্ষেত্র মূলটির মতোই। কার্সরের নিচের উইন্ডোটি `closable` না হলে Close ধূসর থাকে, আর শেষ উইন্ডোটি বন্ধ হলে ডায়ালগও বন্ধ হয়।

## কী

| কী | কাজ |
|---|---|
| Enter, Alt+K | কার্সরের নিচের উইন্ডো দিয়ে উত্তর দেয় |
| Alt+L | সেই উইন্ডোটি বন্ধ করে |
| 1 .. 9 | সেই নম্বরের উইন্ডো দিয়ে উত্তর দেয় |
| Esc | বাতিল করে |
| Alt+H | সাহায্য: অ্যাপ্লিকেশনের `Help` কমান্ড |

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `WindowManagerDialog`](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [উইন্ডো ও মেনু](../10-windows-and-menus.md)
