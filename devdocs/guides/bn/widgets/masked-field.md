<!-- source: 36b89890519f -->
# MaskedField

পাশাপাশি একটি ক্যাপশন ও একটি [MaskedLine](masked-line.md): নির্দিষ্ট জায়গায় অঙ্ক, আর কিছু নয়। [Field](field.md)-এর আকার, ইতিহাস বোতাম ছাড়া।

![একটি ডায়ালগে একটি সময় ধরে রাখা একটি মাস্কড ফিল্ড](../../en/widgets/shots/masked-field.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Python-এ

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` দুই দিকেই ভেতরের লাইনে (`field.entry.value`) পৌঁছায়।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `value` | `""` | লাইনের লেখা (`entry.value`-এর একটি অ্যালিয়াস)। |
| `label_text` | `""` | ক্যাপশন, একটি `~A~` অংশসহ। |
| `label_width` | `12` | লাইন শুরুর আগে ক্যাপশন যতগুলো কলাম নেয়। |
| `mask` | `""` | আকারটি: `9` একটি অঙ্কের জায়গা, বাকি সবকিছু আক্ষরিক। |
| `base` | `10` | একটি জায়গা কোন অঙ্কগুলো নেয়, `0` থেকে `base - 1`। |
| `page_keys` | `True` | PgUp ও PgDn লাইনটিকে দশ ধাপ বদলাবে, নাকি বাইরের দিকে চলে যাবে। |
| `key` | `""` | ফিল্ডটি কী সম্পাদনা করে, নাম দিয়ে, এমন একটি পাতার জন্য যা তার ফিল্ডগুলোতে মান বসায় ও সংগ্রহ করে। |

এর অংশগুলোর id আছে: `caption` (`Label`) ও `entry` (`MaskedLine`)।

## কী

Alt+অক্ষর কীবোর্ড লাইনে নিয়ে যায়; বাকি প্রতিটি কী [MaskedLine](masked-line.md)-এর।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `MaskedField`](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
