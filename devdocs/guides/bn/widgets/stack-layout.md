<!-- source: 420e7b47ef62 -->
# StackLayout

প্রতিটি চাইল্ড পুরো জায়গা জুড়ে, একটির ওপর আরেকটি। চাইল্ডগুলোর ক্রমই তাদের স্তূপের ক্রম: প্রথমটি প্রথমে আঁকা হয়। এটি নিজে কিছুই আঁকে না। বাকিগুলোর `visible` বাইন্ড করে একবারে একটি স্তর দেখান; এখানে রেডিও বোতামগুলো বাছে স্ট্যাক কোন তালিকাটি দেখাবে।

![একটি ডায়ালগ, যাতে একটি তালিকার ওপর দুটি রেডিও বোতাম: প্রথম বোতাম যে তালিকা বাছে স্ট্যাক সেটি দেখায়](../../en/widgets/shots/stack-layout.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## Python-এ

`visible: view.value == 0`-এর মতো একটি মার্কআপ লাইন কম্পাইল হয়ে `bind` হয়:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

একটি লুকানো স্তর আঁকার বাইরে ও ট্যাব ক্রমের বাইরে থাকে, তাই কীবোর্ড কেবল দেখানো স্তরটিতেই পৌঁছায়।

## প্রপার্টি

লেআউটের নিজস্ব কোনো প্রপার্টি নেই, এবং এর চাইল্ডগুলোর `basis` ও `grow` হিন্ট উপেক্ষা করা হয়: একটি স্তরের চাওয়ার মতো কোনো ভাগ নেই। প্রতিটি দৃশ্যমান চাইল্ডকে লেআউটের পুরো আয়তক্ষেত্র দেওয়া হয়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `StackLayout`](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), যা ট্যাবের পেছনে একবারে একটি পাতা দেখায়
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [রিঅ্যাক্টিভ মান](../04-reactive.md)
