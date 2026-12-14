<!-- source: 42c4982f6bf9 -->
# Field

یک عنوان و خطی که آن را نام می‌برد، کنار هم، با دکمهٔ اختیاری `▐↓▌` که خط‌های پیش‌تر تایپ‌شده را باز می‌کند:
یک [Label](label.md)، یک [InputLine](input-line.md) و یک دکمهٔ [History](history-list.md) در یک ردیف. روشی که بیشتر
کادرهای گفتگو با آن یک خط متن می‌خواهند.

![دو فیلد در یک کادر گفتگو، نخستین با یک دکمهٔ تاریخچه](../../en/widgets/shots/field.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

یک فیلد یک سطر ارتفاع دارد؛ `height: 1` را ننویسید. خط‌هایی که در فیلدهای دارای یک `history_id` تایپ می‌شوند، در همهٔ
آن فیلدها پیشنهاد می‌شوند؛ OK خط را ثبت می‌کند، Cancel نمی‌کند.

## در Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` در هر دو جهت به خط درونی (`field.entry.value`) می‌رسد؛ آن را از `accept()` بخوانید.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `value` | `""` | متن درون خط (نام مستعار `entry.value`). |
| `label_text` | `""` | عنوان، با یک بخش `~A~`. |
| `label_width` | `12` | ستون‌هایی که عنوان پیش از آغاز خط می‌گیرد. |
| `history_id` | `""` | تاریخچه‌ای که خط در آن به خاطر می‌سپارد؛ نام بردن از یکی دکمهٔ `▐↓▌` را نمایش می‌دهد که سه ستون می‌گیرد. |
| `choices` | `[]` | فهرستی ثابت که دکمه به جای تاریخچه باز می‌کند. |
| `key` | `""` | آنچه فیلد ویرایش می‌کند، با نام، برای صفحه‌ای که فیلدهایش را مقداردهی و گردآوری می‌کند. |

بخش‌هایش شناسه دارند: `caption` (`Label`)، `entry` (`InputLine`) و `history` (دکمه).

## کلیدها

| کلید | کار آن |
|---|---|
| Alt+حرف | صفحه‌کلید را در خط می‌گذارد؛ حرف همان است که عنوان برجسته کرده |
| Down | تاریخچه یا گزینه‌ها را باز می‌کند |

هر کلید دیگر از آنِ [InputLine](input-line.md) است.

## همچنین ببینید

- [`Field` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md)، [Label](label.md)، [HistoryList](history-list.md)، [MaskedField](masked-field.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
