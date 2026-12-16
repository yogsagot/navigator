<!-- source: ab11515117ab -->
# CheckBoxes

ستونی از جعبه‌های روشن/خاموش مستقل: `TCheckBoxes` در Turbo Vision. `value` آن یک عدد است، یک بیت برای هر گزینه؛
پس سه جعبه که اولی و آخری تیک خورده باشند `0b101` خوانده می‌شوند. یک [Cluster](cluster.md) است، همان‌گونه که
[RadioButtons](radio-buttons.md) هستند.

![سه جعبهٔ انتخاب در یک کادر گفتگو، اولی و آخری تیک‌خورده، میانی نامعین](../../en/widgets/shots/check-boxes.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

تیک‌ها را از Python و به صورت یک عدد مقداردهی کنید: `dialog.options.value = 0b101`.

## در Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

آن را بر پایهٔ بیت یا عنوان بازخوانی کنید:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` جعبه‌ای را به شکل `[?]` نشان می‌دهد، نه روشن و نه خاموش: یک کادر گفتگو برای چند چیزی که با هم همخوان
نیستند. چنین بیتی در `value` خاموش است. یک فشار آن را روشن می‌کند؛ بیتی که در `tristate` باشد می‌تواند دوباره به
`[?]` برگردد.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `items` | `[]` | عنوان‌ها، هر کدام با یک حرف اختیاری `~A~`. |
| `value` | `0` | جعبه‌های تیک‌خورده، بیت *i* برای گزینهٔ *i*. |
| `mixed` | `0` | جعبه‌هایی که به شکل `[?]` نشان داده می‌شوند. |
| `tristate` | `0` | جعبه‌هایی که یک فشار می‌تواند آن‌ها را به `[?]` برگرداند. |
| `sel` | `0` | گزینه‌ای که صفحه‌کلید روی آن است؛ جابه‌جا کردن آن چیزی را تیک نمی‌زند. |
| `enable_mask` | `-1` | گزینه‌هایی که می‌توان تغییرشان داد، برای هر کدام یک بیت؛ بیت پاک‌شده گزینه را خاکستری می‌کند. |
| `tooltips` | `[]` | راهنمای ابزار هر گزینه، هم‌گام با `items`. |
| `checked` | | عنوان‌های تیک‌خورده بدون نشانه‌های `~` (فقط خواندنی). |

ردیف‌هایی بیش از آنچه `height` جا دارد در ستونی دیگر ادامه می‌یابند. نشانه‌ها از `--marks` برنامه (`[X]`،
`[■]`...) یا از ویژگی سبک `look` پیروی می‌کنند.

## کلیدها

| کلید | کار آن |
|---|---|
| Up، Down، Home، End | جابه‌جایی میان گزینه‌ها |
| Left، Right | ستون بعدی، وقتی چند ستون باشد |
| Space | تیک زدن یا برداشتن تیک گزینه |
| Alt+حرف، حرف | تیک زدن یا برداشتن تیک گزینه‌ای که عنوانش آن حرف را برجسته دارد |

یک کلیک گزینهٔ زیر اشاره‌گر را تیک می‌زند.

## همچنین ببینید

- [`CheckBoxes` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md)، [Cluster](cluster.md)، [GroupBox](group-box.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
