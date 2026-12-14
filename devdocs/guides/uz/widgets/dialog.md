<!-- source: 1cf80c3f3072 -->
# Dialog

Tugmalar qatori va javobi bor ramkali, markazga joylashgan modal quti: Turbo Vision ning `TDialog` i. Ushbu
vitrinadagi boshqa har bir boshqaruv elementi odatda shunday oyna ichida turadi. Muloqot oynasi -- bu tugmalari bor
[Modal](modal.md).

![Faylni oʻchirish-oʻchirmaslikni soʻrayotgan, Yes va No tugmalari bor muloqot oynasi](../../en/widgets/shots/dialog.svg)

## Belgilashda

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

## Python da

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

## Ishga tushirish va javobni oʻqish

`execute(app)` muloqot oynasini koʻrsatadi va u yopilganda javob beradi. Ishlovchi uni hech qachon kutmaydi (await):
u buni kutadigan vazifani ishga tushiradi, aks holda kadrlar sikli tiqilib qoladi (deadlock).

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

Javob tugmalar qatoriga bogʻliq; OK `accept()` nima qaytarsa, shu bilan javob beradi:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `title` | `""` | Yuqori chetdagi sarlavha. |
| `buttons` | `"ok-cancel"` | Qator: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` yoki `none`. |
| `prompt` | `""` | Tugmalar ustidagi bir qator matn. |
| `modal_width`, `modal_height` | `50`, `10` | U soʻraydigan oʻlcham; oyna markazga qoʻyiladi. |
| `first_focus` | `None` | Klaviatura birinchi boradigan boshqaruv elementi. |
| `help_topic` | `""` | Klaviatura shu yerda turganda F1 nimani koʻrsatishi. |
| `closable` | `True` | `[■]` burchagi chiziladimi va u oynani yopadimi. |
| `close_on_outside_click` | `False` | Tashqarida bosish uni Esc kabi bekor qiladimi. |
| `buttons_row` | oʻziniki | Muloqot oynasining oʻz tugmalari, Tab tartibida oxirgi; oʻzingiznikini `buttons: "none"` bilan sanab oʻting. |

| Javob | Qator |
|---|---|
| `accept()` / `None` | OK / Cancel yoki Esc |
| `True` / `False` / `None` | Yes / No / Cancel yoki Esc |

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Tab, Shift+Tab | Keyingi yoki oldingi boshqaruv elementi; muloqot oynasining tugmalari oxirida keladi |
| Alt+harf | Sarlavhasida shu harf `~` bilan belgilangan boshqaruv elementi |
| Enter | Standart tugma (OK, Yes) |
| Esc | Bekor qilish: muloqot oynasi `None` bilan javob beradi |

## Shuningdek qarang

- [`Dialog` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
