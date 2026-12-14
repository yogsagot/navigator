<!-- source: 42c4982f6bf9 -->
# Field

একটি ক্যাপশন এবং সেটি যে লাইনের নাম দেয়, পাশাপাশি, সাথে একটি ঐচ্ছিক `▐↓▌` বোতাম যা আগে টাইপ করা লাইনগুলো নামায়: এক সারিতে একটি [Label](label.md), একটি [InputLine](input-line.md) ও একটি [History](history-list.md) বোতাম। বেশিরভাগ ডায়ালগ এভাবেই এক লাইন লেখা চায়।

![একটি ডায়ালগে দুটি ফিল্ড, প্রথমটিতে একটি ইতিহাস বোতাম](../../en/widgets/shots/field.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

একটি ফিল্ড এক সারি উঁচু; `height: 1` লিখবেন না। একই `history_id`-এর ফিল্ডগুলোতে টাইপ করা লাইন তাদের সবাই প্রস্তাব করে; OK লাইনটি লিখে রাখে, Cancel রাখে না।

## Python-এ

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` দুই দিকেই ভেতরের লাইনে (`field.entry.value`) পৌঁছায়; এটি `accept()` থেকে পড়ুন।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `value` | `""` | লাইনের লেখা (`entry.value`-এর একটি অ্যালিয়াস)। |
| `label_text` | `""` | ক্যাপশন, একটি `~A~` অংশসহ। |
| `label_width` | `12` | লাইন শুরুর আগে ক্যাপশন যতগুলো কলাম নেয়। |
| `history_id` | `""` | যে ইতিহাসে লাইনটি মনে রাখা হয়; একটির নাম দিলে `▐↓▌` বোতামটি দেখা যায়, যা তিনটি কলাম নেয়। |
| `choices` | `[]` | ইতিহাসের বদলে বোতামটি যে স্থির তালিকা নামায়। |
| `key` | `""` | ফিল্ডটি কী সম্পাদনা করে, নাম দিয়ে, এমন একটি পাতার জন্য যা তার ফিল্ডগুলোতে মান বসায় ও সংগ্রহ করে। |

এর অংশগুলোর id আছে: `caption` (`Label`), `entry` (`InputLine`) ও `history` (বোতামটি)।

## কী

| কী | কাজ |
|---|---|
| Alt+অক্ষর | কীবোর্ড লাইনে নিয়ে যায়; অক্ষরটি হলো যেটি ক্যাপশন চিহ্নিত করে |
| Down | ইতিহাস বা বাছাইগুলো নামায় |

বাকি প্রতিটি কী [InputLine](input-line.md)-এর।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Field`](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
