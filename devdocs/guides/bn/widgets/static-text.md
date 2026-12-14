<!-- source: ca0c83f4b971 -->
# StaticText

লেখার একটি ব্লক যা মুড়ে পরের লাইনে যায় এবং কখনো কীবোর্ড নেয় না: Turbo Vision-এর `TStaticText`। একটি ডায়ালগের নিজের কথাগুলো এতে থাকে। যে ক্যাপশন একটি কন্ট্রোলের এবং সেটিকে ফোকাস দেয়, সেটি বরং একটি [Label](label.md)।

![একটি ডায়ালগে স্থির লেখা: মোড়ানো একটি অনুচ্ছেদ এবং মাঝখানে বসানো একটি লাইন](../../en/widgets/shots/static-text.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` অন্য কিছু না বললে এক সারি উঁচু: মোড়ানো লেখার জন্য একে একটি `height` দিন।

## Python-এ

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

`text`-এ মান বসিয়ে এর কথা বদলান; এটি আবার আঁকা হয়।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `text` | `""` | লেখাটি। এতে নতুন লাইন এবং একটি `~A~` অংশ থাকতে পারে, যা শর্টকাটের রঙে আঁকা হয়। |
| `align` | `"left"` | `left`, `center` বা `right`, প্রতিটি লাইনের জন্য আলাদাভাবে। |
| `wrap` | `False` | উইজেটের চেয়ে লম্বা লাইন ভেঙে পরের লাইনে নিয়ে যায়; বন্ধ থাকলে লাইনটি কেটে যায়। |
| `links` | `False` | লেখার মধ্যে একটি `http://` বা `https://` ঠিকানাকে এমন হাইপারলিংক হিসেবে লেখে যা টার্মিনাল খুলতে পারে। |

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `StaticText`](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
