<!-- source: 9c2100ae9b4a -->
# Tooltip

যে বক্সে একটি উইজেটের `tooltip` দেখানো হয়: যে উইজেটের টুলটিপ আছে তার ওপর মাউস থামলে navkit পয়েন্টারের পাশে একটি বক্স দেখায়, এবং পরের ইনপুটে সেটি সরিয়ে নেয়। Shift+F11 কীবোর্ড যেখানে আছে সেখানকার টুলটিপ দেখায়, সেই টার্মিনালের জন্য যা থেমে থাকা পয়েন্টারের খবর দেয় না, এবং যিনি মাউসে হাত দেন না তাঁর জন্য। লেখাটি দেন আপনি; বক্সটি বানায় অ্যাপ্লিকেশন।

![একটি ডায়ালগ, যার দ্বিতীয় চেক বক্সে ফোকাস, এবং তার নিচে এর টুলটিপ দেখানো](../../en/widgets/shots/tooltip.svg)

## মার্কআপে

`tooltip` প্রতিটি উইজেটের একটি প্রপার্টি, তাই উইজেটটি যেখানেই ঘোষিত হোক সেখানে এটি একটি লাইন মাত্র:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

একটি ক্লাস্টার প্রতিটি আইটেমের জন্য একটি করে টুলটিপ নেয় (`tooltips`); যে আইটেমের টুলটিপ নেই সেটি ক্লাস্টারের নিজের `tooltip` দেখায়। যে উইজেটের টুলটিপ নেই সেটি দেখায় টুলটিপসহ নিকটতম পূর্বসূরি যা বলে।

## Python-এ

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

ছবিটি দ্বিতীয় চেক বক্সে Shift+F11 চাপার পরের: `app.show_focus_tooltip()` কোড থেকে একই কাজ করে। যে উইজেট একাধিক জিনিস আঁকে সেটি জায়গা অনুযায়ী উত্তর দেয়, `tooltip_at(x, y)` ওভাররাইড করে, এবং সেগুলোর মধ্যে কীবোর্ড কোথায় আছে তা জানায় `tooltip_anchor()` দিয়ে:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## টুলটিপে কী

একটি সাধারণ string যেমন আছে তেমনই দেখানো হয়, টিল্ডেসহ সবকিছু, তাই একটি পাথ কখনো এস্কেপ করতে হয় না। টুলটিপের `key` রঙে একটি কী আলাদা করে দেখাতে লেখাটি `with_keys` দিয়ে তৈরি করুন, যা এটিকে `Markup` বানায়:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## প্রপার্টি

| যেকোনো উইজেটে | বিবরণ |
|---|---|
| `tooltip` | এর ওপর মাউস থামলে যা দেখায়; কিছু না দেখাতে `""`। |
| `tooltip_passes` | নিজের কোনো টুলটিপ না থাকলে এটি পূর্বসূরিদের উত্তর দিতে দেয় কি না। তালিকার স্ক্রল বারে `False`। |
| `tooltip_at(x, y)` | এর নিজের স্থানাঙ্কে একটি বিন্দুর টুলটিপ: ওভাররাইড না করলে `tooltip`। |
| `tooltip_anchor()` | Shift+F11-এর জন্য, এর মধ্যে কীবোর্ড কোথায়: ক্যারেট, নইলে কোণ। |

| অ্যাপ্লিকেশনে | বিবরণ |
|---|---|
| `tooltip_delay` | বক্সটি দেখানোর আগে পয়েন্টার কত মিলিসেকেন্ড থেমে থাকে। |
| `show_focus_tooltip()` | কীবোর্ডের টুলটিপ এখনই দেখায়; যেখানে নেই সেখানে `False`। |

`Tooltip` উইজেটের নিজের আছে `text` (লাইনগুলো `\n` দিয়ে আলাদা) এবং `anchor`, পয়েন্টারের ঘর। এটি নিজেকে অ্যাঙ্করের এক ঘর নিচে ও ডানে বসায়, কিনারা পেরিয়ে গেলে তার বাঁয়ে বা ওপরে, এবং পর্দার চেয়ে চওড়া লাইন মুড়ে দেয়। এর `::key` অংশ `Markup`-এ নাম দেওয়া কীগুলো রাঙায়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Tooltip`](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), নিজে থেকে চলে যাওয়া একটি বক্স
- [Widget](widget.md), যেখানে `tooltip` ঘোষিত
