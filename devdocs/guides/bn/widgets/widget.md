<!-- source: c7cb46934b2d -->
# Widget

navkit-এর বেস ক্লাস, পর্দার সবকিছুই যা: প্যারেন্টের মধ্যে একটি আয়তক্ষেত্র, চাইল্ডসহ, স্টাইলশিট থেকে পাওয়া একটি স্টাইল, এবং একে আঁকার জন্য একটি `render`। আপনার নিজের উইজেট হলো একটি সাবক্লাস, যা তার অবস্থা `reactive` ফিল্ড হিসেবে ঘোষণা করে এবং সেগুলো আঁকে; সেগুলোর কোনোটি যা-ই বদলাক, উইজেটটি আবার আঁকা হয়।

![নিজস্ব একটি উইজেটের আঁকা তিনটি লেভেল মিটার: CPU, Memory ও Disk](../../en/widgets/shots/widget.svg)

## মার্কআপে

যে ডকুমেন্টের রুটের কোনো বেস নেই, `Name:`, সেটি `Widget` থেকে তৈরি। মার্কআপ অন্য উইজেট দিয়ে একটি উইজেট গড়ে; যেটি নিজেকে আঁকে সেটি তা করে তার হাতে লেখা অংশের `render`-এ।

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## Python-এ

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

একটি সাধারণ `Widget` সাবক্লাস কেবল বেস ক্লাসের কীওয়ার্ডগুলো নেয় (জ্যামিতি, `parent`, `inline_style`): এর নিজের রিঅ্যাক্টিভ ফিল্ডগুলো তৈরির পরে বসানো হয়। একটি মার্কআপ কম্পোনেন্ট, এবং একটি [Control](control.md), নিজেদেরগুলোও কীওয়ার্ড হিসেবে নেয়। একটি সাধারণ `Widget` তার চাইল্ডদের নিজের আকারে সাজিয়ে দেয়, যদি না কোনো দিক বাইন্ড করা থাকে: `pin_rect` চারটিই বাইন্ড করে।

একটি শিট নতুন ক্লাসকে তার নাম ধরে স্টাইল করে, এবং এর অংশগুলোকে `::`-এর পরে:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

লেখা আঁকা হয় `draw_text` বা `draw_runs` দিয়ে, কখনো এক এক ঘর করে নয়, যাতে হিব্রু ও আরবি সঠিক ক্রমে আসে।

## সাবক্লাস যা ব্যবহার করে

| নাম | বিবরণ |
|---|---|
| `x`, `y`, `width`, `height` | প্যারেন্টের মধ্যে এর জায়গা। এগুলো ধরে রাখতে বাইন্ড করুন (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`)। |
| `visible` | এটি ও এর চাইল্ডগুলো আঁকা হয় ও এদের কাছে পৌঁছানো যায় কি না। |
| `can_focus` | এটি কীবোর্ড নেয় কি না; `focus()` তা দেয়। |
| `tooltip` | এর ওপর মাউস থামলে যা দেখায়; একাধিক জিনিস আঁকা উইজেটের জন্য `tooltip_at(x, y)`। |
| `inline_style`, `merge_style()` | এর নিজের ঘোষণা, শিটেরগুলোর ওপরে। `style` দুটি থেকেই গণনা করা হয়। |
| `parts`, `part_style(name, **states)` | যে টুকরোগুলো এটি নিজস্ব চেহারায় আঁকে, এবং কোনো অবস্থায় প্রতিটি কেমন দেখায়। |
| `default_height` | কিছু না দেওয়া হলে এর উচ্চতা। |
| `render(surface)` | এটি আঁকে, এর নিজের স্থানাঙ্কে। |
| `mounted()`, `unmounting()` | যখন এটি একটি সজীব ট্রিতে যোগ দেয় এবং ছেড়ে যায়: ইফেক্ট ও টাইমার এখানে শুরু ও বন্ধ হয়। |
| `on_key`, `on_mouse_click`, `on_<event>` | হ্যান্ডলার, সবগুলো `async`; `True` মানে সামলানো হয়েছে। |
| `keys` | একটি কী টেবিল, `{"ctrl+s": Save}`। |
| `add(child)`, `remove(child)` | এর চাইল্ডগুলো। |
| `emit(event)` | এটির ও এর পূর্বসূরিদের কাছে একটি ইভেন্ট পাঠায় (emit)। |

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Widget`](../../../reference/navkit/widget.md#widget)
- [Control](control.md), ডায়ালগ যা কিছুতে ফোকাস দিতে পারে তার বেস
- [Python থেকে উইজেট](../11-widgets-from-python.md) ও [স্টাইলশিট](../06-stylesheets.md)
