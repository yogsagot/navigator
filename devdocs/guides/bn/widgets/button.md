<!-- source: c05477d6bb32 -->
# Button

মাঝখানে ক্যাপশন ও আধা-ব্লকের ছায়াসহ চাপা যায় এমন একটি বক্স: DOS Navigator যেভাবে আঁকে, সেই রূপে Turbo Vision-এর `TButton`। Enter যে বোতামটি চাপবে, `►` ও `◄` সেটিকে চিহ্নিত করে। চাপলে এটি তার `command` চায়, নয়তো একটি ক্লিক পাঠায় (emit)।

![একটি ডায়ালগ, যাতে একটি ফিল্ডের পাশে Browse বোতাম, আর তার নিচে OK ও Cancel](../../en/widgets/shots/button.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

একটি বোতাম দুই সারি উঁচু (তার মুখ ও তার ছায়া), এবং মুখের চেয়ে এক কলাম চওড়া। `on_click:` হলো এক লাইনের হ্যান্ডলার; এমন লাইন না থাকলে, `id`-যুক্ত কোনো চাইল্ডে ক্লিক Python অংশে `on_<id>_click` হিসেবে পৌঁছায়:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python-এ

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

যে বোতাম ক্লিক পাঠানোর বদলে একটি কমান্ড চালায়, সেটি কমান্ডটি `command=` হিসেবে নেয়: একটি কমান্ড ক্লাস বা ইনস্ট্যান্স, যা ঠিক সেভাবেই চাওয়া হয় যেভাবে একটি কী বা মেনু আইটেম চাইত।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `text` | `""` | ক্যাপশন, যাতে একটি `~A~` অংশ সেই অক্ষরটি চিহ্নিত করে যা বোতামটি চাপে। |
| `default` | `False` | ডায়ালগের যেকোনো জায়গা থেকে Enter এই বোতামটি চাপে কি না। প্রতি ডায়ালগে একটি। |
| `command` | `None` | চাপলে যে কমান্ড ক্লাস বা ইনস্ট্যান্স চাওয়া হয়; `None` হলে তার বদলে একটি ক্লিক পাঠানো হয়। |
| `flat` | `False` | ছায়া ছাড়া আঁকা, মুখ পুরো আয়তক্ষেত্র ভরে রাখে: একটি লাইনের পাশে ছোট এক সারির বোতাম। |
| `down` | `False` | চাপা অবস্থায় আঁকা হয় কি না: মাউসের নিচে বা Space-এর নিচে ধরে রাখা অবস্থায়। |

## ইভেন্ট ও কী

| ইভেন্ট | কখন |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, তার Alt+অক্ষর বা একটি ক্লিকে চাপা হলে, এবং তার কোনো `command` না থাকলে |

| কী | কাজ |
|---|---|
| Enter, Space | চাপে; Space ছেড়ে দিলে ক্লিক হয় |
| Alt+অক্ষর | ডায়ালগের যেকোনো জায়গা থেকে কীবোর্ড নিয়ে চাপে |
| Left, Up, Right, Down | সারির পাশের বোতামে কীবোর্ড নেয় |

মাউসের বোতাম এর ওপর ছেড়ে দিলে ক্লিক আসে। এর টুলটিপ সেই কীগুলোর নাম বলে যা এটিকে চাপে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Button`](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md), [ইভেন্ট, কমান্ড ও কী](../05-events-commands-keys.md)
