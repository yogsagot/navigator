<!-- source: 2d50aa797923 -->
# DateButton

تاریخ کی لائن کے ساتھ والا `▐↓▌`، اور وہ `Calendar` جو یہ کھولتا ہے: Turbo Vision کا `TCalendarView`، ایک ایسے کرسر کے ساتھ جو چنتا ہے۔ بٹن اپنی لائن کو `date_format` کے مطابق پڑھتا ہے، اسی دن پر کھلتا ہے (یا آج پر)، اور چنا گیا دن اسی لکھاوٹ میں واپس لکھتا ہے۔ [DateField](date-field.md) ایک کیپشن، ایک لائن اور یہ بٹن ایک ساتھ ہے۔

![ایک تاریخ کی لائن جس کا کیلنڈر مارچ 2026 پر کھلا ہے](../../en/widgets/shots/date-button.svg)

## مارک اپ میں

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

`link` اس لائن کا نام دیتا ہے جسے بٹن پڑھتا اور بھرتا ہے۔ لائن میں Alt+Down کیلنڈر کھولتی ہے، جیسے بٹن پر کلک کرتا ہے۔

## Python میں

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

`button.open()` کوڈ سے کیلنڈر کھولتا ہے؛ یہ `Calendar` لوٹاتا ہے، یا جب لائن تاریخ نہ لے سکے تو `None`۔

## Calendar

کیلنڈر ایک مہینہ دکھاتا ہے: اوپر کی قطار میں دو تیروں کے درمیان مہینہ اور سال، ہفتے کے دنوں کے نام، چھ ہفتے، اور ان کے نیچے کرسر والا دن `date_format` میں لکھا ہوا -- وہی جو چننے پر لکھا جائے گا۔ ہفتے پیر سے شروع ہوتے ہیں (`first_weekday`، یا ہر کیلنڈر کے لیے `CalendarView.default_first_weekday`)۔ مہینے یا سال پر کلک ان کی فہرست کھولتا ہے۔ `CalendarView` فریم کے بغیر یہی گرڈ ہے، اپنی الگ ونڈو کے لیے۔

| `CalendarView` پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `day` | `2000-01-01` | کرسر کے نیچے والا دن؛ دکھایا گیا مہینہ اسی کا مہینہ ہے۔ |
| `first_weekday` | `0` | پہلے کالم کا دن: 0 پیر ہے، 6 اتوار۔ |
| `date_format` | `""` | ہفتوں کے نیچے والی قطار دن کو کیسے لکھتی ہے؛ خالی ہو تو ایسی کوئی قطار نہیں۔ |
| `system` | `"gregorian"` | وہ کیلنڈر جس میں گرڈ ہے، `navml.calendars.SYSTEMS` کی ایک کلید۔ |
| `label` | `""` | وہ کیلنڈر جس میں ہفتوں کے نیچے والی قطار دن لکھتی ہے۔ |
| `compact` | `False` | صرف وہ ہفتے جو مہینے میں ہیں، اور لکھی ہوئی قطار ان کے بالکل نیچے۔ |

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `link` | `None` | وہ لائن جسے بٹن پڑھتا اور بھرتا ہے۔ |
| `date_format` | `"%d-%m-%Y"` | لائن تاریخ کیسے لکھتی ہے، `strftime` کی ہدایات میں۔ |

## کلیدیں

لائن میں:

| کلید | یہ کیا کرتی ہے |
|---|---|
| Alt+Down | کیلنڈر کھولتی ہے |
| Up, Down | کیریٹ کے نیچے والے حصے کے حساب سے تاریخ آگے یا پیچھے کرتی ہیں |

کیلنڈر میں:

| کلید | یہ کیا کرتی ہے |
|---|---|
| Left, Right, Up, Down | ایک دن، ایک ہفتہ |
| PgUp, PgDn | ایک مہینہ |
| Ctrl+PgUp, Ctrl+PgDn | ایک سال |
| Home, End | مہینے کا پہلا اور آخری دن |
| T | آج |
| M, Y | مہینوں یا سالوں کی فہرست کھولتی ہیں |
| Tab, Shift+Tab | دنوں، مہینے اور سال کے درمیان |
| Enter, Space | دن چنتی ہیں: وہ لائن میں چلا جاتا ہے |
| Esc | بند کرتی ہے، لائن کو ویسا ہی چھوڑتے ہوئے |

کسی دن پر کلک اسے چنتا ہے؛ کسی تیر پر کلک، یا ماؤس کا پہیہ، مہینہ بدلتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `DateButton`](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md)، [TimeButton](time-button.md)، [MaskedLine](masked-line.md)،
  [HistoryList](history-list.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
