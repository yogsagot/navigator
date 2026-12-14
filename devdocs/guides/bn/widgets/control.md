<!-- source: bb334b16b18d -->
# Control

ডায়ালগ যেসব কিছুতে কীবোর্ড দিতে পারে, তাদের সবার ভিত্তি: Turbo Vision-এর ফোকাস নিতে পারা ভিউ। `Control` হলো এমন একটি [Widget](widget.md), যা নিষ্ক্রিয় (disabled) না থাকলে ফোকাস নেয়, নিজের `~X~` অক্ষরে সাড়া দেয় এবং ঘোষিত প্রপার্টিগুলোকে কনস্ট্রাক্টরের কীওয়ার্ড হিসেবে নেয়। লাইব্রেরিতে নেই এমন কন্ট্রোলের জন্য এর সাবক্লাস বানান।

![Control-এর ওপর বানানো একটি পরিমাণ বাড়ানো-কমানোর স্টেপার ও একটি OK বোতাম সহ ডায়ালগ](../../en/widgets/shots/control.svg)

## মার্কআপে

কন্ট্রোলের মার্কআপ অংশ ঘোষণা করে সে কী ধরে রাখে; সে কীভাবে আঁকে এবং কী কী করে, তা হাতে লেখা অংশের কাজ (`stepper.nml`-এর পাশে `stepper.py`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

ডায়ালগে বসালে এটি অন্য যেকোনো কন্ট্রোলের মতোই: `text: "~Q~uantity"` ও `value: 3` সহ `Stepper:`, আর ডায়ালগের Tab ক্রম, এর অক্ষর ও `disabled` সঙ্গে সঙ্গেই কাজ করে।

## Python-এ

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared`-ই `Stepper(value=3)`-কে কাজ করায়: ক্লাসের ঘোষিত প্রতিটি রিঅ্যাক্টিভ মান একটি কীওয়ার্ড। ডায়ালগের প্রথম কন্ট্রোল কীবোর্ড নেয়, তাই ছবিতে স্টেপারটি ফোকাসে দেখা যায়।

স্টাইলশিট একে এর ক্লাসের নাম, অংশ ও অবস্থা দিয়ে সাজায় (থিমের নিজের ভেরিয়েবলগুলো একে ডায়ালগের চেহারায় রাখে):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Widget-এ এটি যা যোগ করে

| নাম | বিবরণ |
|---|---|
| `accepts_focus` | ক্লাস অ্যাট্রিবিউট: সক্রিয় থাকলে এটি কীবোর্ড নিত কি না। [Label](label.md)-এর ক্ষেত্রে `False`। |
| `disabled` | এটিকে Tab ক্রম থেকে সরিয়ে ধূসর করে; এটি বা এর কোনো পূর্বসূরি নিষ্ক্রিয় থাকা পর্যন্ত `inert` সত্য। |
| `can_focus` | `accepts_focus and not inert`-এ বাইন্ড করা: পড়ুন, এতে মান দেবেন না। |
| `key` | এটি কী সম্পাদনা করে, নাম দিয়ে, এমন পাতার জন্য যা এই নামেই তার কন্ট্রোলগুলোতে মান বসায় ও সংগ্রহ করে। |
| `shortcut` | গণিত মান: এর `text`-এর `~letter~`, ছোট হাতের, অথবা `""`। |
| `shortcut_match(letter)` | অক্ষরটি এখন এর কাছে পৌঁছায় কি না। |
| `activate(letter)` | অক্ষরটি কী করে: ফোকাস দেয়, যদি না সাবক্লাস আরও কিছু বলে (বোতাম চাপা পড়ে)। |
| `on_mouse_click` | বাঁ বোতাম চাপলে ফোকাস দেয় এবং কিছুই দাবি করে না: ওভাররাইড থেকে আগে একে ডাকুন। |

`parse_shortcut("~O~K")` দেয় `("OK", 0, "o")`; `shortcut_runs` ও `draw_caption` একটি ক্যাপশনকে তার অক্ষর হাইলাইট করে এক কলেই আঁকে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Control`](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), চেক বক্স ও রেডিও বোতামের পেছনের কন্ট্রোল
- [Widget](widget.md), এবং [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
