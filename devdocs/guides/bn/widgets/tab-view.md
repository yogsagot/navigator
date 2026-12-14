<!-- source: 3fe14bd186e9 -->
# TabView

ট্যাবের একটি সারির পেছনে পাতা, একবারে একটি পাতা দেখানো: এমন ডায়ালগের জন্য যা সেটিংসের কয়েকটি গ্রুপ ধরে রাখে। প্রতিটি চাইল্ড একটি পাতা, আর এর ট্যাবের ক্যাপশন হলো পাতার `title`। `TabPage` হলো এমন পাতা যা এর বেশি কিছু নয়: শিরোনাম সহ একটি ধারক, যার কন্ট্রোলগুলো ডায়ালগের id রাখে।

![তিনটি ট্যাব সহ একটি ডায়ালগ, এর General পাতা দেখা যাচ্ছে](../../en/widgets/shots/tab-view.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

একটি পাতার প্রথম সারি হলো ট্যাবগুলোর ভিত্তিরেখা: এর কন্ট্রোলগুলো `y: 1` বা তার নিচ থেকে সাজান, যেমন একটি ডায়ালগে যার প্রথম সারি তার ফ্রেম। প্রতিটি id ডায়ালগের, তা যে পাতাতেই থাকুক (`dialog.temp.value`)।

## Python-এ

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

যেকোনো উইজেট পাতা হতে পারে: `title` প্রপার্টি সহ নিজের একটি কম্পোনেন্ট `TabPage`-এর মতোই কাজ করে। পাতা বদলান `tabs.select(index)` দিয়ে, কখনো `current`-এ মান দিয়ে নয়: `select` অন্যগুলোকে লুকায় এবং কীবোর্ডও সরায়।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `current` | `0` | দেখানো পাতার সূচক। `select()` দিয়ে বদলান। |
| `side` | `"top"` | `top`: পাতার ওপরে বাক্সে ঘেরা ট্যাব; `left`: এর পাশে ট্যাবের একটি কলাম; `simple`: একটি রেখার ওপরে খালি ক্যাপশন। |
| `tooltips` | `[]` | প্রতিটি ট্যাবের টুলটিপ, পাতাগুলোর সঙ্গে মিলিয়ে। |
| `joins_frame` | `False` | স্ট্রিপের দুই প্রান্ত প্যারেন্টের ফ্রেমের ওপর পড়ে কি না, T-সংযোগে তার সঙ্গে মিলে। |
| `TabPage.title` | `""` | পাতার ট্যাবের ক্যাপশন। |

স্টাইল প্রপার্টি: ট্যাব ও ভিত্তিরেখার জন্য `border` (`single`); অংশ `::tab`, `::selected`, `::arrow` ও `::current`।

| মেথড | কাজ |
|---|---|
| `select(index)` | শুধু *index* পাতাটি দেখায় এবং তাকে কীবোর্ড দেয় |
| `pages` | পাতাগুলো, ট্যাবের ক্রমে |
| `page_of(widget)` | একটি উইজেট যে পাতায় আছে |

## কী

| কী | কাজ |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | পরের বা আগের পাতা, পাতার যেকোনো জায়গা থেকে (Ctrl+Tab, Ctrl+Shift+Tab-ও) |
| PgDn, PgUp | একই, যদি না কীবোর্ড থাকা কন্ট্রোলটি এগুলো নেয় |
| Left, Right, Home, End | কীবোর্ড স্ট্রিপে থাকলে: আরেকটি ট্যাব |
| Tab | স্ট্রিপ থেকে পাতার ভেতরে, যেখানে কীবোর্ড শেষবার ছিল |

ডায়ালগের Tab ক্রমে স্ট্রিপটি সবার শেষে আসে, বোতামগুলোর পরে। একটি ট্যাবে ক্লিক করলে সেটি বাছাই হয়; যে ট্যাবগুলো আঁটে না সেগুলো `←` ও `→`-এর মধ্যে স্ক্রল করে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `TabView`](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [লাইব্রেরি রেফারেন্সে `TabPage`](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
