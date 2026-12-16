<!-- source: 1cf80c3f3072 -->
# Dialog

Շրջանակով, կենտրոնում տեղադրված մոդալ պատուհան՝ կոճակների շարքով և պատասխանով. Turbo Vision-ի `TDialog`-ը։ Այս ցուցափեղկի մյուս կառավարման տարրերը սովորաբար ապրում են դրանում։ Երկխոսության պատուհանը [Modal](modal.md) է՝ կոճակներով։

![Երկխոսության պատուհան, որը հարցնում է՝ ջնջե՞լ ֆայլը, Yes և No կոճակներով](../../en/widgets/shots/dialog.svg)

## Նշագրման մեջ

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

## Python-ում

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

## Գործարկելը և պատասխանը կարդալը

`execute(app)` կանչը ցույց է տալիս երկխոսության պատուհանը և պատասխանում, երբ այն փակվում է։ Մշակիչը երբեք չի սպասում դրան (await). այն սկսում է առաջադրանք (task), որը սպասում է, այլապես կադրերի ցիկլը կխցանվի (deadlock)։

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

Թե ինչ է պատասխանում պատուհանը, կախված է կոճակների շարքից. OK-ը պատասխանում է այն, ինչ վերադարձնում է `accept()`-ը.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `title` | `""` | Վերին եզրի մակագրությունը։ |
| `buttons` | `"ok-cancel"` | Շարքը. `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` կամ `none`։ |
| `prompt` | `""` | Տեքստի տող կոճակների վերևում։ |
| `modal_width`, `modal_height` | `50`, `10` | Պահանջվող չափը. պատուհանը տեղադրվում է կենտրոնում։ |
| `first_focus` | `None` | Կառավարման տարրը, որին առաջինը հասնում է ստեղնաշարը։ |
| `help_topic` | `""` | Ինչ է ցույց տալիս F1-ը, քանի դեռ ստեղնաշարն այստեղ է։ |
| `closable` | `True` | Արդյոք `[■]` անկյունը նկարվում է և փակում պատուհանը։ |
| `close_on_outside_click` | `False` | Արդյոք պատուհանից դուրս սեղմումը չեղարկում է այն, ինչպես Esc-ը։ |
| `buttons_row` | իր սեփականը | Երկխոսության պատուհանի սեփական կոճակները՝ վերջինը անցման կարգում. ձեր սեփականները թվարկեք `buttons: "none"`-ի հետ։ |

| Պատասխան | Շարք |
|---|---|
| `accept()` / `None` | OK / Cancel կամ Esc |
| `True` / `False` / `None` | Yes / No / Cancel կամ Esc |

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Tab, Shift+Tab | Հաջորդ կամ նախորդ կառավարման տարրը. երկխոսության պատուհանի կոճակները վերջինն են |
| Alt+տառ | Կառավարման տարրը, որի մակագրությունը այդ տառը նշում է `~`-ով |
| Enter | Լռելյայն կոճակը (OK, Yes) |
| Esc | Չեղարկում. պատուհանը պատասխանում է `None` |

## Տե՛ս նաև

- [`Dialog` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
