<!-- source: 6d035ea79436 -->
# RadioButtons

ستونی از گزینه‌ها که دقیقاً یکی از آن‌ها برگزیده می‌شود: `TRadioButtons` در Turbo Vision. `value` آن اندیس گزینهٔ برگزیده است. یک [Cluster](cluster.md) است، همان‌گونه که [CheckBoxes](check-boxes.md) هست.

![سه دکمهٔ رادیویی در یک کادر گفتگو که دومی برگزیده است](../../en/widgets/shots/radio-buttons.svg)

## در نشانه‌گذاری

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

## در Python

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

پاسخ را به‌صورت اندیس یا به‌صورت عنوانش بخوانید:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `items` | `[]` | عنوان‌ها، هر کدام با یک حرف `~A~` اختیاری. |
| `value` | `0` | اندیس گزینهٔ برگزیده. |
| `sel` | `0` | گزینه‌ای که صفحه‌کلید روی آن است؛ در اینجا جابه‌جا کردنش گزینه را هم برمی‌گزیند. |
| `enable_mask` | `-1` | گزینه‌هایی که می‌توان برگزید، برای هر کدام یک بیت؛ بیت پاک‌شده گزینه را خاکستری می‌کند. |
| `tooltips` | `[]` | راهنمای ابزار هر گزینه، هم‌گام با `items`. |
| `choice` | | عنوان برگزیده، بدون نشانهٔ `~` آن (فقط خواندنی). |

ردیف‌هایی بیش از آنچه `height` جای می‌دهد، در ستونی دیگر ادامه می‌یابند.

## کلیدها

| کلید | کار آن |
|---|---|
| Up، Down، Home، End | حرکت، و برگزیدن گزینه‌ای که به آن رسیده‌اید |
| Left، Right | ستون بعدی، وقتی چند ستون هست |
| Space | برگزیدن گزینه |
| Alt+حرف، حرف | برگزیدن گزینه‌ای که عنوانش آن حرف را برجسته کرده است |

کلیک گزینهٔ زیر اشاره‌گر را برمی‌گزیند.

## همچنین ببینید

- [`RadioButtons` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md)، [ChoiceField](choice-field.md)، [Cluster](cluster.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
