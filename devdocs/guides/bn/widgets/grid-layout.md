<!-- source: 579f523063ca -->
# GridLayout

সমান ঘরে সাজানো চাইল্ড, নির্দিষ্ট সংখ্যক কলাম চওড়া, সারি ধরে ধরে ভরা। এটি নিজে কিছুই আঁকে না: শুধু চাইল্ডগুলোকে বসায়, তাই এখানে একে একটি ডায়ালগে বোতামের একটি কীপ্যাড ধরে রাখা অবস্থায় দেখানো হয়েছে।

![তিন-বাই-তিন গ্রিডে নয়টি বোতাম সহ একটি ডায়ালগ](../../en/widgets/shots/grid-layout.svg)

## মার্কআপে

চাইল্ডগুলো কোনো `x`, `y` বা আকার নেয় না: লেআউট প্রত্যেককে একটি ঘর দেয়। লেআউট নিজে ডায়ালগের অন্য যেকোনো চাইল্ডের মতো বসানো হয়।

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Python-এ

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

পরে যোগ করা কোনো চাইল্ড (`keys.add(...)`) বা লুকানো কোনো চাইল্ড (`button.visible = False`) বাকিগুলোকে আবার সাজায়: লুকানো চাইল্ড কোনো ঘর পায় না।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `columns` | `1` | এক সারিতে কয়টি ঘর। দৃশ্যমান চাইল্ডদের যত সারি লাগে, তত সারি থাকে। |
| `spacing` | `0` | দুটি কলামের মধ্যে এবং দুটি সারির মধ্যে ফাঁকা ঘর। |

প্রতিটি কলাম অন্য সব কলামের সমান চওড়া এবং প্রতিটি সারি সমান উঁচু; ভাগের পরে যে ঘর বাকি থাকে, তা যায় শেষের কলাম ও সারিগুলোতে। কোনো স্প্যান নেই, কলামভিত্তিক আকারও নেই, এবং চাইল্ডদের `basis` ও `grow` হিন্ট উপেক্ষা করা হয়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `GridLayout`](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md#লেআউট)
