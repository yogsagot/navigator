<!-- source: a743ccc0260b -->
# Modal

ایک مقررہ، درمیان میں رکھا گیا، فریم والا باکس جو بند ہونے تک سارا ان پٹ اپنے پاس رکھتا ہے: وہ فریم، عنوان اور بند کرنے کا آئیکن جو ہر [Dialog](dialog.md) میں ہوتا ہے، بٹنوں اور جواب کے بغیر۔ اسے ایسے باکس کے لیے استعمال کریں جو کچھ دکھاتا ہے اور جسے کوڈ ہٹاتا ہے، جیسے "please wait"؛ جو کچھ پوچھے اس کے لیے `Dialog` استعمال کریں۔

![ایک موڈل باکس جو بتاتا ہے کہ یہ ایک ڈائریکٹری پڑھ رہا ہے](../../en/widgets/shots/modal.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

سائز `modal_width` اور `modal_height` سے بائنڈ ہے، اور باکس درمیان میں رکھا جاتا ہے: یہی سیٹ کریں، `width` اور `height` کبھی نہیں، ورنہ دکھائے جانے پر باکس پوری اسکرین تک پھیل جاتا ہے۔

## Python میں

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

موڈل کا کوئی `execute()` نہیں: اسے ایپلیکیشن کے `overlay()` سے دکھائیں اور `close()` سے ہٹائیں۔ جب تک یہ دکھائی دے رہا ہو، اس کے باہر کلیدیں اور کلک کسی تک نہیں پہنچتے، اور بند ہونے پر فوکس وہیں لوٹ جاتا ہے جہاں تھا۔

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `title` | `""` | اوپر کے کنارے پر درمیان میں، دونوں طرف ایک خالی جگہ کے ساتھ۔ |
| `modal_width`, `modal_height` | `50`, `10` | وہ سائز جو یہ مانگتا ہے؛ اسے درمیان میں رکھا جاتا ہے۔ |
| `closable` | `True` | آیا `[■]` کونا ڈرا کیا جاتا ہے اور اس پر کلک باکس بند کر دیتا ہے۔ |
| `first_focus` | `None` | وہ کنٹرول جس پر کی بورڈ سب سے پہلے جاتا ہے، ورنہ ٹیب ترتیب میں پہلا۔ |
| `help_topic` | `""` | جب تک کی بورڈ یہاں ہو، F1 کیا دکھاتا ہے۔ |

اسٹائل پراپرٹیز: `border` (ڈیفالٹ `double`) اور حصے `::title` اور `::icon`۔ موڈل سایہ ڈالتا ہے۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Alt+حرف | اس کنٹرول کو فعال کرتی ہے جس کا کیپشن اس حرف کو `~` سے نشان زد کرتا ہے |

Tab اور Esc [Dialog](dialog.md) کی ہیں؛ سادہ موڈل انہیں اپنے کنٹرولز پر چھوڑ دیتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Modal`](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md)، [Window](window.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
