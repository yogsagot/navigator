<!-- source: 312ba75240ee -->
# Cluster

এক কলাম [চেক বক্স](check-boxes.md) ও এক কলাম [রেডিও বোতামের](radio-buttons.md) মধ্যে যা সাধারণ, Turbo Vision-এর `TCluster`: এমন একটি [Control](control.md), যা নিজের আইটেমগুলো নিজেই আঁকে (প্রতিটি একটি ক্যাপশন, সামনে একটি চিহ্ন), তীর-কী দিয়ে সেগুলোর মধ্যে চলে এবং প্রতিটি আইটেমের অক্ষরে সাড়া দেয়। নিজস্ব নিয়মওয়ালা বাছাইয়ের জন্য এর সাবক্লাস বানান; একটি আইটেমের চিহ্ন কী দেখায় এবং Space তাতে কী করে, সাবক্লাসগুলোর পার্থক্য কেবল এটুকুই।

![একটি ডায়ালগ, যেখানে পাঁচটি টপিংয়ের মধ্যে দুটি বাছা যায়; দুটি বাছা হলে বাকিগুলো ধূসর হয়ে যায়](../../en/widgets/shots/cluster.svg)

## মার্কআপে

Python-এ লেখা একটি সাবক্লাস লাইব্রেরির ক্লাস্টারগুলোর মতোই মার্কআপে বসানো হয়, এবং এর `items` তাদের মতোই অনুবাদ হয়:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

আপনার নিজের ক্লাসটি একটি নিজস্ব মডিউলে চলে গেলে, এর জায়গায় সেটি ইমপোর্ট করুন (`from myapp.picks import Picks`)।

## Python-এ

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

বাকিটা বেস ক্লাস করে: তীর-কী ধূসর আইটেম পেরিয়ে যায়, ক্লিক বা অক্ষর সেটি নেয় না, এবং চিহ্নগুলো আসে অ্যাপ্লিকেশনের চেহারা থেকে (`[X]`, `(•)`, বা বক্স)। আইটেমের চেয়ে খাটো একটি ক্লাস্টার দ্বিতীয় কলামে গড়িয়ে যায়।

একটি টাইপ সিলেক্টর পুরো হায়ারার্কি জুড়ে ক্লাসের নাম মেলায়, তাই `Cluster::item:disabled` এমনিতেই সেই আইটেমগুলো ধূসর করে যা এটি নিতে পারে না; এর রং দেওয়া এর নিজের কাজ, এখানে ডায়ালগের ক্লাস্টার রঙে:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

এর বদলে `CheckBoxes`-এর সাবক্লাস বানালে তার চেহারাও উত্তরাধিকারে পাবেন।

## সাবক্লাস যা ওভাররাইড করে

| মেথড | বেস ক্লাসের উত্তর | যা ঠিক করে |
|---|---|---|
| `chosen(index)` | `False` | আইটেমটি চালু কি না। |
| `toggle(index)` | কিছুই না | Space, একটি ক্লিক বা আইটেমের অক্ষর কী করে। |
| `mark_index(index)` | বাছা হলে `1`, নইলে `0` | পাঁচটি চিহ্নের কোনটি দেখায়: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`। |
| `mark_states(index)` | `{"checked": chosen}` | যে অবস্থাগুলো দিয়ে `::mark` অংশের স্টাইল ঠিক হয়। |
| `item_enabled(index)` | এর `enable_mask` বিট | এটি বাছা যায় কি না। |

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `items` | `[]` | ক্যাপশনগুলো, প্রতিটিতে ঐচ্ছিক একটি `~letter~`। |
| `value` | `0` | যা বাছা হয়েছে; এর অর্থ সাবক্লাসের ঠিক করা (প্রতি আইটেমে একটি বিট, একটি সূচক)। |
| `sel` | `0` | কীবোর্ড কোন আইটেমে আছে। একে সরানো মানে বাছা নয়। |
| `enable_mask` | `-1` | প্রতি আইটেমে একটি বিট: মুছে দেওয়া বিট সেটিকে ধূসর করে। |
| `tooltips` | `[]` | প্রতি আইটেমে একটি, `items`-এর সঙ্গে তাল মিলিয়ে; `""` হলে ক্লাস্টারের `tooltip`-এ ফিরে যায়। |
| `look` (স্টাইল) | `auto` | চিহ্নগুলো: `auto` অ্যাপ্লিকেশনকে অনুসরণ করে, নয়তো নাম ধরে একটি সেট। |

অংশ: `::item`, `::mark` ও `::shortcut`, সঙ্গে `:selected` (ফোকাসে থাকাকালীন কীবোর্ডের আইটেম) ও `:disabled`। কী: Up/Down সরায়, Left/Right এক কলাম সরায়, Home/End, Space টগল করে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Cluster`](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) ও [RadioButtons](radio-buttons.md), লাইব্রেরির দুটি
- [Control](control.md), এর বেস ক্লাস
