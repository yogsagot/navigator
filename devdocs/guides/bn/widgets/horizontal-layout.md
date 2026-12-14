<!-- source: c5561b764015 -->
# HorizontalLayout

চাইল্ডগুলো পাশাপাশি, বাঁ থেকে ডানে, প্রতিটি লেআউটের সমান উঁচু। লেআউট প্রতিটি চাইল্ডের প্রস্থ হিসাব করে, তাই এর চাইল্ডরা কোনো `x`, `width` বা `anchors` নেয় না: প্রতিটি স্টাইল হিন্ট `basis` ও `grow` দিয়ে জায়গা চায়। লেআউট নিজে কিছুই আঁকে না।

![একটি খোঁজার সারি: একটি লেবেল, বাকি জায়গা নেওয়া একটি ইনপুট লাইন, এবং একটি বোতাম](../../en/widgets/shots/horizontal-layout.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

ডায়ালগটি টেনে বড় করুন, কেবল ইনপুট লাইনটিই বাড়বে। যে চাইল্ড কিছু বলে না তার `grow: 1`, এবং বাকি জায়গা সে তার সহোদরদের সঙ্গে সমানভাবে ভাগ করে নেয়। একটি স্টাইলশিট নিয়ম একবারে পুরো একটি ক্লাসের জন্য এটি বলে দেয়: `Dialog Button { basis: 10; grow: 0 }`।

প্রতিটি চাইল্ড লেআউটের সমান উঁচু। সারিটি এক ঘর উঁচু, তাই বোতামটি `flat`, কারণ বোতামের ছায়ার জন্য একটি দ্বিতীয় সারি লাগে।

## Python-এ

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

আগে থেকেই তৈরি একটি উইজেটে `merge_style({"basis": 10, "grow": 0})` তার বিদ্যমান স্টাইলের সঙ্গে হিন্টগুলো যোগ করে।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `spacing` | `0` | দৃশ্যমান দুটি চাইল্ডের মধ্যে ফাঁকা ঘর। |
| `justify` | `"start"` | `start`, `center` বা `end`: কোনো চাইল্ড না বাড়লে এবং তারা সারিটি না ভরালে চাইল্ডগুলো কোথায় বসে। |

প্রতিটি চাইল্ড দুটি স্টাইল হিন্ট বহন করে, যা লেআউট পড়ে:

| হিন্ট | ডিফল্ট | বিবরণ |
|---|---|---|
| `basis` | `0` | চাইল্ড যত ঘর চায়, সবার আগে, ক্রম অনুযায়ী দেওয়া হয়। |
| `grow` | `1` | প্রতিটি basis দেওয়ার পর যা বাকি থাকে তাতে এর ভার; `0` এটিকে এর basis-এই রাখে। |

লুকানো চাইল্ড কোনো জায়গা বা ফাঁক পায় না। কোনো চাইল্ডের স্টাইল বদলালে বা সেটি লুকালে বাকিগুলো আবার সাজানো হয়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `HorizontalLayout`](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md#লেআউট)
