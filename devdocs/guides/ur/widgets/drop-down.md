<!-- source: ea6e78e6edaf -->
# DropDown

وہ باکس جو ایک بٹن ڈائیلاگ باکس کی کسی لائن پر کھولتا ہے: فریم والا، سایہ ڈالتا ہوا، ڈائیلاگ باکس کے اوپر موڈل کے طور پر رکھا گیا، اور Esc سے، کسی انتخاب سے یا اس سے باہر کلک سے دوبارہ ہٹا دیا جاتا ہے۔ یہ ایسا ویجٹ نہیں جسے آپ رکھتے ہیں بلکہ وہ بیس ہے جو لائبریری کی تینوں ڈراپ ڈاؤن فہرستوں میں مشترک ہے -- [HistoryList](history-list.md) (ایک فہرست)، [DateButton](date-button.md) کا `Calendar` (ایک مہینہ) اور [TimeButton](time-button.md) کا `TimePicker` (گھڑی کا ڈائل) -- اور آپ کی اپنی ڈراپ ڈاؤن فہرست کی بیس بھی۔

![ایک ChoiceField جس کی صارفین کی فہرست ڈائیلاگ باکس کے اوپر کھلی ہے](../../en/widgets/shots/drop-down.svg)

## مارک اپ میں

ڈراپ ڈاؤن فہرست کبھی اعلان نہیں کی جاتی: وہ بٹن اعلان کیا جاتا ہے جو اسے کھولتا ہے۔ یہاں ایک [ChoiceField](choice-field.md) کا `▐↓▌` اس کے `choices` کی ایک `HistoryList` کھولتا ہے:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Python میں

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` اسے کوڈ سے کھولتا ہے، جیسے کوئی کلید یا لائن پر کلک کھولتا ہے۔

## اپنی ڈراپ ڈاؤن فہرست

`DropDown` کو اس ویو کے بعد مکس کریں جو یہ ہے، اسے اسکرین کوآرڈینیٹس میں `pin_rect` سے رکھیں اور ایپلیکیشن کے `overlay` کو دے دیں۔ `close()` اسے ہٹا دیتا ہے:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `close_on_outside_click` | `True` | کیا باہر کلک اسے بند کرتا ہے، جیسے Esc کرتا ہے۔ |
| `shadow` | `True` | ونڈو کا سایہ ڈالتا ہے (ایک کلاس ایٹریبیوٹ)۔ |

یہ شروع سے موڈل ہے: بند ہونے تک کی بورڈ اسی میں رہتا ہے۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Esc | کچھ چنے بغیر اسے بند کرنا |
| Enter، ڈبل کلک | چننا (ویو کا اپنا `choose()`) |

ویو کی اپنی کلیدیں پہلے آتی ہیں: `HistoryList` تیروں سے حرکت کرتی ہے اور آپ کے ٹائپ کرتے ہی تلاش کرتی ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `DropDown`](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md)، [ChoiceField](choice-field.md)، [DateButton](date-button.md)، [TimeButton](time-button.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
