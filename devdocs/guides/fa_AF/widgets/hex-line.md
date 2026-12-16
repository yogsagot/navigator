<!-- source: 3ba862d1356b -->
# HexLine

بایت‌های متن یک خط دیگر به‌صورت جفت‌های شانزده‌شانزدهی، که به‌صورت شانزده‌شانزدهی ویرایش می‌شوند: `THexLine` از DOS
Navigator، که کادر *یافتن* نمایشگر آن را زیر *جستجوی* می‌گذارد. متن [InputLine](input-line.md) ای را که `link` آن
نام می‌برد نشان می‌دهد و ویرایش می‌کند؛ تایپ کردن در هر کدام هر دو را تغییر می‌دهد.

![کادر گفتگویی با یک خط متن و، زیر آن، همان متن به‌صورت بایت‌های شانزده‌شانزدهی](../../en/widgets/shots/hex-line.svg)

## در نشانه‌گذاری

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## در Python

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` بایت‌ها را نگه می‌دارد. آن‌ها متن در `encoding` هستند، اما یک ویرایش شانزده‌شانزدهی می‌تواند بایت‌هایی بسازد که
در آن کدگذاری متن نیستند (`FF` در UTF-8): `data` آن‌ها را نگه می‌دارد، و خط متن برای آنچه رمزگشایی نمی‌شود `U+FFFD`
نشان می‌دهد. وقتی بایت‌ها را می‌خواهید، `data` را بخوانید، نه متن را.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `link` | `None` | `InputLine` ای که این ویجت متن آن را نشان می‌دهد؛ در نشانه‌گذاری، یک `id` از همان سند. |
| `encoding` | `"utf-8"` | متن به چه کدگذاری‌ای به بایت تبدیل می‌شود. |
| `data` | `b""` | بایت‌ها، که در هر ویرایش به‌طور کامل جایگزین می‌شوند. |
| `cursor` | `0` | بایتی که مکان‌نما روی آن است. |
| `low` | `False` | آیا مکان‌نما روی نیم‌بایت پایین بایت است. |

## کلیدها

| کلید | کار آن |
|---|---|
| `0`-`9`، `A`-`F` | نیم‌بایت بالا، سپس پایین را تنظیم می‌کند، سپس یک گام پیش می‌رود؛ پس از پایان، نخست یک بایت `00` افزوده می‌شود |
| Left، Right | یک نیم‌بایت گام برمی‌دارد |
| Backspace | بایت پیشین را حذف می‌کند (روی نیم‌بایت پایین، بایت زیر مکان‌نما را) |
| Delete | بایت زیر مکان‌نما را حذف می‌کند |
| Up | کنترل قبلی، مانند Shift+Tab |

هر کلید چاپ‌پذیر دیگری بلعیده می‌شود. Tab، Enter و Esc از آنِ کادر گفتگو هستند. دو مکان‌نما از یکدیگر پیروی می‌کنند،
و خط روی صفحهٔ آینه‌شده از چپ به راست می‌ماند.

## همچنین ببینید

- [`HexLine` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md)، [MaskedLine](masked-line.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
