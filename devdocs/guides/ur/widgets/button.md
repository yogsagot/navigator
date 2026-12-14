<!-- source: c05477d6bb32 -->
# Button

دبایا جانے والا ایک باکس، جس کا کیپشن درمیان میں ہوتا ہے اور جس کے نیچے آدھے بلاک کا سایہ ہوتا ہے: Turbo Vision کا `TButton`، جیسا DOS Navigator اسے ڈرا کرتا ہے۔ `►` اور `◄` اس بٹن کو نشان زد کرتے ہیں جسے Enter دبائے گا۔ دبانے پر یہ اپنی `command` مانگتا ہے، یا ایک کلک بھیجتا ہے۔

![ایک ڈائیلاگ باکس جس میں ایک فیلڈ کے ساتھ Browse بٹن ہے، OK اور Cancel کے اوپر](../../en/widgets/shots/button.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

بٹن دو قطاریں اونچا ہوتا ہے (اس کا چہرہ اور اس کا سایہ) اور اپنے چہرے سے ایک کالم زیادہ چوڑا۔ `on_click:` ایک سطری ہینڈلر ہے؛ اگر یہ سطر نہ ہو تو `id` والے کسی چائلڈ پر کلک Python والے نصف تک `on_<id>_click` کے طور پر پہنچتا ہے:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python میں

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

جو بٹن کلک بھیجنے کے بجائے کوئی کمانڈ چلاتا ہے، وہ اسے `command=` کے طور پر لیتا ہے: ایک کمانڈ کلاس یا انسٹینس، جسے اسی طرح مانگا جاتا ہے جیسے کوئی کلید یا مینو آئٹم مانگتا۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `text` | `""` | کیپشن، جس میں ایک `~A~` حصہ اس حرف کو نشان زد کرتا ہے جو بٹن دباتا ہے۔ |
| `default` | `False` | آیا Enter ڈائیلاگ باکس میں کہیں سے بھی یہ بٹن دباتا ہے۔ ہر ڈائیلاگ باکس میں ایک۔ |
| `command` | `None` | دبانے پر مانگی جانے والی کمانڈ کلاس یا انسٹینس؛ `None` ہو تو اس کے بجائے کلک بھیجا جاتا ہے۔ |
| `flat` | `False` | سائے کے بغیر ڈرا کیا جاتا ہے، چہرہ پورا مستطیل بھرتا ہے: کسی لائن کے ساتھ ایک قطار والا چھوٹا بٹن۔ |
| `down` | `False` | آیا یہ دبا ہوا ڈرا کیا جاتا ہے: ماؤس یا Space کے نیچے تھاما ہوا۔ |

## ایونٹس اور کلیدیں

| ایونٹ | کب |
|---|---|
| `ClickEvent` (`on_click`) | Enter، Space، اس کے Alt+حرف یا کلک سے دبایا گیا، اور اس کی کوئی `command` نہیں |

| کلید | یہ کیا کرتی ہے |
|---|---|
| Enter, Space | اسے دبائیں؛ Space چھوڑنے پر کلک کرتی ہے |
| Alt+حرف | ڈائیلاگ باکس میں کہیں سے بھی کی بورڈ اس پر لاتی ہے اور دباتی ہے |
| Left, Up, Right, Down | کی بورڈ کو قطار کے ساتھ والے بٹن پر لے جاتی ہیں |

کلک اس وقت آتا ہے جب ماؤس کا بٹن اس کے اوپر چھوڑا جائے۔ اس کا ٹول ٹپ ان کلیدوں کے نام بتاتا ہے جو اسے دباتی ہیں۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Button`](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md)، [Dialog](dialog.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)، [ایونٹس، کمانڈز اور کلیدیں](../05-events-commands-keys.md)
