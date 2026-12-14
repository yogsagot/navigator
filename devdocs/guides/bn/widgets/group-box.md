<!-- source: 9e5d10a7bc22 -->
# GroupBox

সম্পর্কিত কন্ট্রোলগুলোর চারপাশে শিরোনামসহ একটি একক ফ্রেম, যেমন DOS Navigator-এর *সিস্টেম তথ্য* তার বক্সগুলো আঁকত: Turbo Vision-এর ফ্রেমে ঘেরা ভিউ, যার ওপরের লাইনে একটি লেবেল। এটি কখনো কীবোর্ড নেয় না; এর ভেতরের কন্ট্রোলগুলো নেয়।

![দুটি চেক বক্সের চারপাশে Options শিরোনামের একটি গ্রুপ বক্স](../../en/widgets/shots/group-box.svg)

## মার্কআপে

চাইল্ডগুলো বসানো হয় বক্সের নিজের স্থানাঙ্কে; ফ্রেম প্রতিটি দিকের বাইরের সারি ও কলাম নেয়, তাই প্রথম ফাঁকা ঘর হলো `x: 1`, `y: 1`।

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Python-এ

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `title` | `""` | ওপরের কিনারায় ক্যাপশন, দুই ঘর ভেতরে, দুই পাশে একটি করে ফাঁকা ঘর; একটি `~A~` অংশ শর্টকাটের রঙে আঁকা হয়। ফাঁকা হলে: কোনো ক্যাপশন নেই। |

| স্টাইল প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `border` | `single` | ফ্রেমের অক্ষরগুলো: বক্সের অক্ষরসেটগুলোর একটি (`single`, `double`...)। |

এর অংশ (part) হলো `title` ও `shortcut`, যাতে একটি স্টাইলশিট ক্যাপশন ও তার চিহ্নিত অক্ষরটি রাঙাতে পারে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `GroupBox`](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [স্টাইলশিট](../06-stylesheets.md)
