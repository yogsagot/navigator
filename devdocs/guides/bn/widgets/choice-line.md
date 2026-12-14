<!-- source: ff1567019586 -->
# ChoiceLine

এমন একটি লাইন যাতে বেছে নিয়ে মান বসানো হয়, কখনো টাইপ করা হয় না: এর লেখা কেবল একটি স্থির তালিকা থেকেই আসতে পারে, যা পাশের `▐↓▌` বোতামটি নামিয়ে খোলে। দেখতে ও ফোকাস নেওয়ায় এটি একটি [InputLine](input-line.md)-এর মতো, তাই টাইপের ভুল ঘটতে পারে না। বেশিরভাগ ডায়ালগ এটি ব্যবহার করে [ChoiceField](choice-field.md)-এর মাধ্যমে, যা ক্যাপশন ও বোতাম যোগ করে।

!["root" ধারণ করা একটি চয়েস লাইন, পাশে তালিকা খোলার বোতাম](../../en/widgets/shots/choice-line.svg)

## মার্কআপে

তালিকাটি বোতামের: একটি `History`, যাকে `choices` দেওয়া হয়েছে এবং লাইনটির সঙ্গে লিংক করা হয়েছে:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Python-এ

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` কোড থেকে তালিকাটি খোলে; `owner.value` হলো বেছে নেওয়া মান।

## প্রপার্টি

`ChoiceLine` [InputLine](input-line.md)-এর প্রপার্টির সঙ্গে নতুন কোনো প্রপার্টি যোগ করে না: `value` হলো লেখাটি, বোতামের `choices`-এর একটি, অথবা যা দিয়ে এটিকে আগে থেকে বসানো হয়েছিল। তালিকাটি হলো লিংক করা `History`-এর `choices`।

## কী

| কী | কাজ |
|---|---|
| নিচের কীগুলো ছাড়া যেকোনো কী, Enter সহ | তালিকাটি খোলা; ছাপা যায় এমন কী তালিকার খোঁজও শুরু করে, তাই `ro` লিখলে `root`-এ পৌঁছায় |
| Tab, Shift+Tab, Esc, Alt+অক্ষর | ডায়ালগের হাতে ছেড়ে দেওয়া |
| Up, Down | ডায়ালগের হাতে ছেড়ে দেওয়া |

ক্লিক করলেও তালিকাটি খোলে; পেস্ট প্রত্যাখ্যান করা হয়। খোলা তালিকায় Enter বা ডাবল-ক্লিক এন্ট্রিটি নেয়, আর Esc লাইনটিকে আগের মতোই রেখে দেয়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `ChoiceLine`](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
