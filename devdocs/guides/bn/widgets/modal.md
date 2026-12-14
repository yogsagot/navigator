<!-- source: a743ccc0260b -->
# Modal

একটি স্থির, মাঝখানে বসানো, ফ্রেমে ঘেরা বক্স, যা বন্ধ না হওয়া পর্যন্ত সব ইনপুট নিজের কাছে রাখে: প্রতিটি [Dialog](dialog.md)-এর ফ্রেম, শিরোনাম ও বন্ধ করার আইকন, তবে বোতাম ও উত্তর ছাড়া। কিছু দেখায় এবং কোড যাকে সরিয়ে নেয় এমন বক্সের জন্য এটি ব্যবহার করুন, যেমন একটি "অনুগ্রহ করে অপেক্ষা করুন"; যা কিছু জিজ্ঞেস করে তার জন্য একটি `Dialog` ব্যবহার করুন।

![একটি মোডাল বক্স, যা বলছে এটি একটি ডিরেক্টরি পড়ছে](../../en/widgets/shots/modal.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

আকারটি `modal_width` ও `modal_height`-এর সঙ্গে বাইন্ড করা, এবং বক্সটি মাঝখানে বসানো: এগুলো সেট করুন, কখনো `width` ও `height` নয়, নইলে দেখানোর সময় বক্সটি পুরো স্ক্রিন জুড়ে টেনে বড় হয়ে যায়।

## Python-এ

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

একটি মোডালের কোনো `execute()` নেই: অ্যাপ্লিকেশনের `overlay()` দিয়ে এটি দেখান এবং `close()` দিয়ে সরান। এটি দেখানো থাকাকালীন এর বাইরের কী ও ক্লিক কোথাও পৌঁছায় না, এবং এটি বন্ধ হলে ফোকাস যেখানে ছিল সেখানে ফিরে যায়।

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `title` | `""` | ওপরের কিনারায় মাঝখানে, দুই পাশে একটি করে স্পেস। |
| `modal_width`, `modal_height` | `50`, `10` | যে আকার এটি চায়; এটি মাঝখানে বসানো হয়। |
| `closable` | `True` | `[■]` কোণটি আঁকা হয় কি না, এবং তাতে ক্লিক করলে বক্স বন্ধ হয় কি না। |
| `first_focus` | `None` | কীবোর্ড প্রথমে যে কন্ট্রোলে যায়, নয়তো ট্যাব ক্রমের প্রথমটিতে। |
| `help_topic` | `""` | কীবোর্ড এখানে থাকাকালীন F1 যা দেখায়। |

স্টাইল প্রপার্টি: `border` (ডিফল্ট `double`) এবং `::title` ও `::icon` অংশ। একটি মোডাল ছায়া ফেলে।

## কী

| কী | কাজ |
|---|---|
| Alt+অক্ষর | যে কন্ট্রোলের ক্যাপশন সেই অক্ষরটি `~` দিয়ে চিহ্নিত করে, সেটি সক্রিয় করে |

Tab ও Esc একটি [Dialog](dialog.md)-এর; একটি খালি মোডাল এগুলো তার কন্ট্রোলগুলোর হাতে ছেড়ে দেয়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Modal`](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
