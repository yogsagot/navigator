<!-- source: 1cf80c3f3072 -->
# Dialog

ফ্রেমে ঘেরা, মাঝখানে বসানো একটি মোডাল বক্স, যাতে এক সারি বোতাম ও একটি উত্তর থাকে: Turbo Vision-এর `TDialog`। এই শোরুমের বাকি প্রতিটি কন্ট্রোল সাধারণত একটির ভেতরেই থাকে। একটি ডায়ালগ হলো বোতামসহ একটি [Modal](modal.md)।

![একটি ফাইল মুছবে কি না জিজ্ঞেস করা একটি ডায়ালগ, Yes ও No সহ](../../en/widgets/shots/dialog.svg)

## মার্কআপে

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

## Python-এ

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

## চালানো ও উত্তর পড়া

`execute(app)` ডায়ালগটি দেখায় এবং এটি বন্ধ হলে উত্তর দেয়। একটি হ্যান্ডলার কখনো এটির জন্য await করে না: এটি এমন একটি টাস্ক শুরু করে যা await করে, নইলে ফ্রেম লুপ ডেডলকে আটকে যায়।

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

উত্তর কী হবে তা বোতামের সারির ওপর নির্ভর করে; OK উত্তর দেয় `accept()` যা ফেরত দেয় তা-ই:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `title` | `""` | ওপরের প্রান্তের ক্যাপশন। |
| `buttons` | `"ok-cancel"` | সারিটি: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` বা `none`। |
| `prompt` | `""` | বোতামগুলোর ওপরে এক লাইন লেখা। |
| `modal_width`, `modal_height` | `50`, `10` | যে আকার এটি চায়; এটি মাঝখানে বসানো হয়। |
| `first_focus` | `None` | যে কন্ট্রোলে কীবোর্ড প্রথমে যায়। |
| `help_topic` | `""` | কীবোর্ড এর ভেতরে থাকার সময় F1 যা দেখায়। |
| `closable` | `True` | `[■]` কোণটি আঁকা হবে কি না এবং তা এটি বন্ধ করবে কি না। |
| `close_on_outside_click` | `False` | বাইরে একটি ক্লিক Esc-এর মতো এটি বাতিল করবে কি না। |
| `buttons_row` | এর নিজস্ব | ডায়ালগের নিজস্ব বোতামগুলো, ট্যাব ক্রমে সবার শেষে; `buttons: "none"` দিয়ে নিজের বোতামের তালিকা দিন। |

| উত্তর | সারি |
|---|---|
| `accept()` / `None` | OK / Cancel বা Esc |
| `True` / `False` / `None` | Yes / No / Cancel বা Esc |

## কী

| কী | কাজ |
|---|---|
| Tab, Shift+Tab | পরের বা আগের কন্ট্রোল; ডায়ালগের বোতামগুলো সবার শেষে আসে |
| Alt+অক্ষর | যে কন্ট্রোলের ক্যাপশন সেই অক্ষরটি `~` দিয়ে চিহ্নিত করে |
| Enter | ডিফল্ট বোতাম (OK, Yes) |
| Esc | বাতিল: ডায়ালগ `None` উত্তর দেয় |

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Dialog`](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
