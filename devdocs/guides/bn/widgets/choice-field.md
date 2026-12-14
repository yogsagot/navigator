<!-- source: 5cc31465d886 -->
# ChoiceField

একটি ক্যাপশন, একটি [ChoiceLine](choice-line.md) এবং তার বাছাইগুলো নামিয়ে দেওয়া `▐↓▌` বোতাম, এক সারিতে: এমন একটি [Field](field.md), যার মান একটি স্থির তালিকার কোনো একটিই হতে পারে। শুধু মার্কআপে লেখা, তিনটি চাইল্ডের একটি `HorizontalLayout`।

![একটি ডায়ালগে দুটি বাছাই ফিল্ড, মালিক "root" ও গ্রুপ "staff"](../../en/widgets/shots/choice-field.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Python-এ

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` ও `choices` হলো লাইনের ও বোতামের প্রপার্টির alias, তাই কলারকে কখনো ভেতরে হাত দিতে হয় না: `dialog.owner.value`। একটি alias তার লক্ষ্যে পৌঁছায় কেবল ফিল্ডটি তার চাইল্ডগুলো বানিয়ে ফেলার পরে, তাই এগুলো কনস্ট্রাক্টরের কীওয়ার্ড হিসেবে নয়, তৈরির পরে সেট করুন।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `label_text` | `""` | ক্যাপশন, যাতে একটি `~A~` অক্ষর লাইনে ফোকাস আনে। |
| `label_width` | `12` | লাইনের আগে ক্যাপশন যত কলাম নেয়। |
| `value` | `""` | লাইনের লেখা: `choices`-এর একটি, বা যা দিয়ে এটি শুরুতে ভরা হয়েছিল। |
| `choices` | `[]` | বোতাম যা নামিয়ে দেখায়। |
| `key` | `""` | নাম ধরে এটি কী সম্পাদনা করে, এমন পাতার জন্য যা তার ফিল্ডগুলো ভরে ও সংগ্রহ করে। |

এটি এক সারি উঁচু; এর নিচে `height: 1` লিখবেন না। চাইল্ডগুলো হলো `caption`, `entry` ও `history`।

## কী

[ChoiceLine](choice-line.md)-এর মতোই: Tab, Shift+Tab, Esc, Up, Down ও Alt+অক্ষর ছাড়া প্রতিটি কী তালিকাটি নামায়, আর ছাপার যোগ্য কী তাতে খোঁজে। Alt ও ক্যাপশনের অক্ষর কীবোর্ডকে লাইনে আনে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `ChoiceField`](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
