<!-- source: 1cf80c3f3072 -->
# Dialog

فریم والا، درمیان میں رکھا گیا، موڈل باکس جس میں بٹنوں کی ایک قطار اور ایک جواب ہوتا ہے: Turbo Vision کا `TDialog`۔ اس شوروم کا ہر دوسرا کنٹرول عموماً کسی ایک ڈائیلاگ باکس میں رہتا ہے۔ ڈائیلاگ باکس بٹنوں والا ایک [Modal](modal.md) ہے۔

![ایک ڈائیلاگ باکس جو پوچھتا ہے کہ آیا فائل مٹانی ہے، Yes اور No کے ساتھ](../../en/widgets/shots/dialog.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Python میں

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## اسے چلانا اور جواب پڑھنا

`execute(app)` ڈائیلاگ باکس دکھاتا ہے اور اس کے بند ہونے پر جواب دیتا ہے۔ ہینڈلر کبھی اس کا await نہیں کرتا: وہ ایک ٹاسک شروع کرتا ہے جو await کرے، ورنہ فریم لوپ ڈیڈ لاک ہو جاتا ہے۔

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

جواب کیا ہوگا، یہ بٹنوں کی قطار پر منحصر ہے؛ OK وہی جواب دیتا ہے جو `accept()` لوٹاتا ہے:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `title` | `""` | اوپری کنارے پر کیپشن۔ |
| `buttons` | `"ok-cancel"` | قطار: `ok`، `ok-cancel`، `ok-cancel-help`، `yes-no`، `yes-no-cancel` یا `none`۔ |
| `prompt` | `""` | بٹنوں کے اوپر متن کی ایک لائن۔ |
| `modal_width`, `modal_height` | `50`, `10` | وہ سائز جو یہ مانگتا ہے؛ یہ درمیان میں رکھا جاتا ہے۔ |
| `first_focus` | `None` | وہ کنٹرول جس پر کی بورڈ پہلے جاتا ہے۔ |
| `help_topic` | `""` | جب تک کی بورڈ یہاں ہو، F1 کیا دکھاتا ہے۔ |
| `closable` | `True` | آیا `[■]` کونا ڈرا ہوتا ہے اور اسے بند کرتا ہے۔ |
| `close_on_outside_click` | `False` | آیا باہر کا کلک اسے منسوخ کرتا ہے، جیسے Esc کرتا ہے۔ |
| `buttons_row` | اس کے اپنے | ڈائیلاگ باکس کے اپنے بٹن، ٹیب ترتیب میں آخر میں؛ اپنے بٹن `buttons: "none"` کے ساتھ درج کریں۔ |

| جواب | قطار |
|---|---|
| `accept()` / `None` | OK / Cancel یا Esc |
| `True` / `False` / `None` | Yes / No / Cancel یا Esc |

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Tab، Shift+Tab | اگلا یا پچھلا کنٹرول؛ ڈائیلاگ باکس کے بٹن آخر میں آتے ہیں |
| Alt+حرف | وہ کنٹرول جس کا کیپشن اس حرف کو `~` سے نشان زد کرتا ہے |
| Enter | ڈیفالٹ بٹن (OK، Yes) |
| Esc | منسوخ: ڈائیلاگ باکس `None` جواب دیتا ہے |

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Dialog`](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md)، [ButtonRow](button-row.md)، [GroupBox](group-box.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
