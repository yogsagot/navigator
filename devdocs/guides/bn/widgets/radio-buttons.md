<!-- source: 6d035ea79436 -->
# RadioButtons

বাছাইয়ের একটি কলাম, যার ঠিক একটিই নেওয়া হয়: Turbo Vision-এর `TRadioButtons`। এর `value` হলো নেওয়া বাছাইটির সূচক। এটি একটি [Cluster](cluster.md), যেমন [CheckBoxes](check-boxes.md)।

![একটি ডায়ালগে তিনটি রেডিও বোতাম, দ্বিতীয়টি নেওয়া](../../en/widgets/shots/radio-buttons.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python-এ

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

উত্তরটি সূচক হিসেবে বা তার ক্যাপশন হিসেবে পড়ুন:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `items` | `[]` | ক্যাপশনগুলো, প্রতিটি ঐচ্ছিক একটি `~A~` অক্ষর সহ। |
| `value` | `0` | নেওয়া আইটেমের সূচক। |
| `sel` | `0` | কীবোর্ড যে আইটেমে আছে; এখানে এটি সরালে আইটেমটিও নেওয়া হয়। |
| `enable_mask` | `-1` | যে আইটেমগুলো নেওয়া যায়, প্রতিটির জন্য একটি বিট; মুছে দেওয়া বিট আইটেমটিকে ধূসর করে। |
| `tooltips` | `[]` | প্রতিটি আইটেমের টুলটিপ, `items`-এর সঙ্গে মিলিয়ে। |
| `choice` | | নেওয়া ক্যাপশন, তার `~` চিহ্ন ছাড়া (শুধু পড়ার জন্য)। |

`height`-এ যত সারি ধরে তার বেশি হলে বাকিগুলো আরেকটি কলামে যায়।

## কী

| কী | কাজ |
|---|---|
| Up, Down, Home, End | সরে, এবং যে আইটেমে সরল সেটি নেয় |
| Left, Right | পরের কলাম, যখন একাধিক কলাম থাকে |
| Space | আইটেমটি নেয় |
| Alt+অক্ষর, অক্ষর | যে আইটেমের ক্যাপশন অক্ষরটি চিহ্নিত করে, সেটি নেয় |

একটি ক্লিক পয়েন্টারের নিচের আইটেমটি নেয়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `RadioButtons`](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
