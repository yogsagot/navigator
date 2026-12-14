<!-- source: 2d50aa797923 -->
# DateButton

একটি তারিখের লাইনের পাশের `▐↓▌`, এবং এটি যে `Calendar` নামায়: বাছাই করা কার্সরসহ Turbo Vision-এর `TCalendarView`। বোতামটি তার লাইন `date_format` অনুযায়ী পড়ে, সেই দিনে (বা আজকের দিনে) খোলে, এবং বাছাই করা দিনটি একই বানানে লাইনে লিখে দেয়। একটি [DateField](date-field.md) হলো একটি ক্যাপশন, একটি লাইন ও এই বোতাম, একসঙ্গে।

![একটি তারিখের লাইন, যার ক্যালেন্ডার March 2026-এ নামানো](../../en/widgets/shots/date-button.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` সেই লাইনের নাম দেয় যা বোতামটি পড়ে ও ভরে। লাইনে Alt+Down ক্যালেন্ডারটি নামায়, যেমন বোতামে একটি ক্লিক করে।

## Python-এ

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` কোড থেকে ক্যালেন্ডারটি নামায়; এটি `Calendar` ফেরত দেয়, বা লাইনটি তারিখ নিতে না পারলে `None`।

## Calendar

ক্যালেন্ডার একটি মাস দেখায়: ওপরের সারিতে দুটি তীরের মাঝে মাস ও বছর, সপ্তাহের দিনের নাম, ছয়টি সপ্তাহ, এবং তাদের নিচে কার্সরের নিচের দিনটি `date_format`-এ লেখা -- বাছাই করলে যা লেখা হবে। সপ্তাহ সোমবারে শুরু হয় (`first_weekday`, বা প্রতিটি ক্যালেন্ডারের জন্য `CalendarView.default_first_weekday`)। মাস বা বছরে একটি ক্লিক সেগুলোর একটি তালিকা নামায়। `CalendarView` হলো ফ্রেম ছাড়া সেই একই গ্রিড, নিজস্ব একটি উইন্ডোর জন্য।

| `CalendarView` প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `day` | `2000-01-01` | কার্সরের নিচের দিন; দেখানো মাসটি এর মাস। |
| `first_weekday` | `0` | প্রথম কলামের সপ্তাহের দিন: 0 হলো সোমবার, 6 হলো রবিবার। |
| `date_format` | `""` | সপ্তাহগুলোর নিচের সারি দিনটি কীভাবে লেখে; খালি হলে এমন কোনো সারি নেই। |
| `system` | `"gregorian"` | গ্রিডটি যে ক্যালেন্ডারে, `navml.calendars.SYSTEMS`-এর একটি কী। |
| `label` | `""` | সপ্তাহগুলোর নিচের সারি যে ক্যালেন্ডারে দিনটি লেখে। |
| `compact` | `False` | মাসে যতগুলো সপ্তাহ আছে কেবল ততগুলো, আর লেখা সারিটি ঠিক তাদের নিচে। |

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `link` | `None` | যে লাইন বোতামটি পড়ে ও ভরে। |
| `date_format` | `"%d-%m-%Y"` | লাইন একটি তারিখ কীভাবে লেখে, `strftime`-এর নির্দেশকে। |

## কী

লাইনে:

| কী | কাজ |
|---|---|
| Alt+Down | ক্যালেন্ডার নামায় |
| Up, Down | ক্যারেটের নিচের ঘর অনুযায়ী তারিখ এক ধাপ বদলায় |

ক্যালেন্ডারে:

| কী | কাজ |
|---|---|
| Left, Right, Up, Down | এক দিন, এক সপ্তাহ |
| PgUp, PgDn | এক মাস |
| Ctrl+PgUp, Ctrl+PgDn | এক বছর |
| Home, End | মাসের প্রথম ও শেষ দিন |
| T | আজ |
| M, Y | মাস বা বছরের তালিকা নামায় |
| Tab, Shift+Tab | দিন, মাস ও বছরের মধ্যে |
| Enter, Space | দিনটি বাছে: এটি লাইনে যায় |
| Esc | বন্ধ করে, লাইন যেমন ছিল তেমন রেখে |

একটি দিনে ক্লিক সেটি বাছে; একটি তীরে ক্লিক, বা চাকা, মাস ঘোরায়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `DateButton`](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
