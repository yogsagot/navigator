<!-- source: b17231b80132 -->
# Label

পাশের কন্ট্রোলের একটি ক্যাপশন: Turbo Vision-এর `TLabel`। এর চিহ্নিত অক্ষর, বা এতে একটি ক্লিক, কীবোর্ডকে সেই কন্ট্রোলে নিয়ে যায় যার নাম এর `link` দেয়, এবং সেই কন্ট্রোলের কাছে কীবোর্ড থাকাকালীন এটি উজ্জ্বল হয়ে থাকে।

![একটি ডায়ালগে দুটি ইনপুট লাইনের পাশে দুটি লেবেল](../../en/widgets/shots/label.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` একই ডকুমেন্টের একটি `id` নেয়। একটি ক্যাপশন ও তার লাইন পাশাপাশি এতই সাধারণ যে তার নিজস্ব একটি উইজেট আছে: [Field](field.md)।

## Python-এ

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `text` | `""` | ক্যাপশন, যাতে একটি `~A~` অংশ সেই অক্ষরটি চিহ্নিত করে যা এখানে পৌঁছায়। |
| `align` | `"left"` | `left`, `center` বা `right`। |
| `link` | `None` | এই ক্যাপশন যে কন্ট্রোলের; মার্কআপে, একই ডকুমেন্টের একটি `id`। |

## কী

| কী | কাজ |
|---|---|
| Alt+অক্ষর | কীবোর্ডকে লিঙ্ক করা কন্ট্রোলে নিয়ে যায়, অক্ষরটি সেটি যা `~` চিহ্নিত করে |

লেবেলে একটি ক্লিকও একই কাজ করে। লেবেল নিজে কখনো কীবোর্ড নেয় না।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Label`](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
