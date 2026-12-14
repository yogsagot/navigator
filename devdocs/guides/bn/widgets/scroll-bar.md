<!-- source: ced21dbcbf18 -->
# ScrollBar

প্রতিটি প্রান্তে একটি তীর ও একটি থাম্বসহ একটি বার, যা দেখায় একটি ভিউ তার নিজের চেয়ে লম্বা কিছুর কোথায় আছে: Turbo Vision-এর `TScrollBar`। এটি মাউসের জন্য একটি উপায় এবং কখনো কীবোর্ড নেয় না; কীগুলো এর পাশের ভিউয়ের। একটি [ListViewer](list-viewer.md)-এ আগে থেকেই একটি আছে; এই পাতাটি আপনার নিজের একটি ভিউয়ের জন্য।

![একটি ডায়ালগে একটি খাড়া ও একটি আড়াআড়ি স্ক্রল বার](../../en/widgets/shots/scroll-bar.svg)

## মার্কআপে

**একটি স্ক্রল বার নিজে না সরে ইভেন্ট পাঠায় (emit)।** একটি ক্লিক, টেনে নেওয়া বা হুইল একটি `ScrollEvent` তোলে, যা চাওয়া মানটি বহন করে; মালিক সিদ্ধান্ত নেয়, এবং `value` সেট করে বারটি (ও তার ভিউ) সরায়:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

একটি বাইন্ড করা `value` (`value: parent.top`) হলো সাধারণ রূপ: তখন হ্যান্ডলার বারের বদলে যার সাথে এটি বাইন্ড করা তা সরায়।

## Python-এ

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` কোড থেকে একই জিনিস চায়: এটি পাঠায়, আর কিছুই সরায় না।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` বা `horizontal`। |
| `value` | `0` | ভিউ কোথা থেকে শুরু হয়, 0 থেকে `maximum` পর্যন্ত। |
| `maximum` | `0` | সবচেয়ে বড় `value`। শূন্য: স্ক্রল করার কিছু নেই, পুরো ট্র্যাক এবং কোনো থাম্ব নেই। |
| `page` | `1` | ট্র্যাকে একটি ক্লিক কতদূর সরায়, এবং থাম্ব কত লম্বা আঁকা হয়। |
| `step` | `1` | একটি তীরে একটি ক্লিক কতদূর সরায়। |

| স্টাইল প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `chars` | টার্মিনালের | তীর, ট্র্যাক ও থাম্ব কোন অক্ষরগুলো দিয়ে আঁকা হয়। |

এর অংশগুলো হলো `arrow` ও `thumb`, যাতে একটি স্টাইলশিট এগুলোকে ট্র্যাক থেকে আলাদা রং দিতে পারে।

## ইভেন্ট ও মাউস

| ইভেন্ট | যা বহন করে | কখন |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: ব্যবহারকারী কোথায় যেতে চেয়েছেন | একটি ক্লিক, থাম্ব টেনে নেওয়া, হুইল |

- একটি তীরে চাপ `step` পরিমাণ সরায়, ট্র্যাকে `page` পরিমাণ, এবং চাপা অংশের ওপর ধরে রাখলে দুটোই বারবার হয়।
- থাম্বে চাপ দিলে তা টেনে নেওয়া যায়: ছেড়ে দেওয়া পর্যন্ত বারটি মাউস ধরে রাখে।
- হুইলের প্রতিটি খাঁজ তিন ধাপ সরায়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `ScrollBar`](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [ইভেন্ট, কমান্ড ও কী](../05-events-commands-keys.md)
