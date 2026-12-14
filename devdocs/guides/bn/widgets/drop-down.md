<!-- source: ea6e78e6edaf -->
# DropDown

যে বাক্সটি একটি বোতাম ডায়ালগের লাইনের ওপর নামিয়ে দেয়: ফ্রেমে ঘেরা, ছায়া ফেলে, মোডাল হিসেবে ডায়ালগের ওপর বসানো, আর Esc, কোনো বাছাই বা এর বাইরে ক্লিক করলে আবার সরে যায়। এটি আপনার বসানোর মতো উইজেট নয়, বরং লাইব্রেরির তিনটি ড্রপ-ডাউনের সাধারণ ভিত্তি -- [HistoryList](history-list.md) (একটি তালিকা), [DateButton](date-button.md)-এর `Calendar` (একটি মাস) ও [TimeButton](time-button.md)-এর `TimePicker` (একটি ঘড়ির মুখ) -- এবং আপনার নিজের ড্রপ-ডাউনেরও ভিত্তি।

![ডায়ালগের ওপর ব্যবহারকারীদের তালিকা নামানো একটি বাছাই ফিল্ড](../../en/widgets/shots/drop-down.svg)

## মার্কআপে

ড্রপ-ডাউন কখনো ঘোষণা করা হয় না: যে বোতাম একে নামায়, সেটিই ঘোষিত হয়। এখানে একটি [ChoiceField](choice-field.md)-এর `▐↓▌` তার `choices`-এর একটি `HistoryList` নামায়:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Python-এ

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` কোড থেকে এটি নামায়, যেমন লাইনে একটি কী বা ক্লিক করে।

## নিজের ড্রপ-ডাউন

`DropDown`-কে এর ভিউয়ের পরে মিক্সিন হিসেবে যোগ করুন, স্ক্রিনের স্থানাঙ্কে `pin_rect` দিয়ে বসান এবং অ্যাপ্লিকেশনের `overlay`-এর হাতে দিন। `close()` এটি সরিয়ে নেয়:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `close_on_outside_click` | `True` | বাইরে ক্লিক করলে Esc-এর মতো এটি বন্ধ হয় কি না। |
| `shadow` | `True` | উইন্ডোর মতো ছায়া ফেলে (একটি ক্লাস অ্যাট্রিবিউট)। |

এটি শুরু থেকেই মোডাল: বন্ধ না হওয়া পর্যন্ত কীবোর্ড এর ভেতরেই থাকে।

## কী

| কী | কাজ |
|---|---|
| Esc | কিছু না বেছে এটি বন্ধ করে |
| Enter, ডাবল-ক্লিক | বাছাই করে (ভিউয়ের নিজের `choose()`) |

ভিউয়ের নিজের কীগুলো আগে আসে: একটি `HistoryList` তীরচিহ্ন দিয়ে সরে এবং টাইপ করার সঙ্গে সঙ্গে খোঁজে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `DropDown`](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
