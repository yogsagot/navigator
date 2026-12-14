<!-- source: 3ba862d1356b -->
# HexLine

بایت‌های متن یک خط دیگر به‌صورت جفت‌های هگز، که به‌صورت هگز ویرایش می‌شوند: `THexLine` در DOS Navigator، که کادر
*یافتن* نمایشگر آن را زیر *جستجوی* می‌گذارد. متن [InputLine](input-line.md)ای را که `link` آن نام می‌برد نشان می‌دهد
و ویرایش می‌کند؛ تایپ در هر کدام هر دو را تغییر می‌دهد.

![کادر گفتگویی با یک خط متن و، زیر آن، همان متن به‌صورت بایت‌های هگز](../../en/widgets/shots/hex-line.svg)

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

`data` بایت‌ها را نگه می‌دارد. آن‌ها متن هستند در `encoding`، اما ویرایش هگز می‌تواند بایت‌هایی بسازد که در آن
کدگذاری متن نیستند (`FF` در UTF-8): `data` آن‌ها را نگه می‌دارد، و خط متن برای آنچه رمزگشایی نمی‌شود `U+FFFD` نشان
می‌دهد. وقتی بایت‌ها را می‌خواهید، `data` را بخوانید، نه متن را.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `link` | `None` | `InputLine`ای که این ویجت متنش را نشان می‌دهد؛ در نشانه‌گذاری، یک `id` از همان سند. |
| `encoding` | `"utf-8"` | متن در قالب بایت چگونه است. |
| `data` | `b""` | بایت‌ها، که با هر ویرایش یکجا جایگزین می‌شوند. |
| `cursor` | `0` | بایتی که مکان‌نما روی آن است. |
| `low` | `False` | آیا مکان‌نما روی نیم‌بایت پایین بایت است. |

## کلیدها

| کلید | کار آن |
|---|---|
| `0`-`9`، `A`-`F` | تنظیم نیم‌بایت بالا، سپس پایین، سپس رفتن به جلو؛ پس از پایان، نخست یک بایت `00` افزوده می‌شود |
| Left، Right | یک نیم‌بایت گام برداشتن |
| Backspace | حذف بایت پیشین (یا بایت زیر مکان‌نما، وقتی روی نیم‌بایت پایین آن است) |
| Delete | حذف بایت زیر مکان‌نما |
| Up | کنترل قبلی، مانند Shift+Tab |

هر کلید چاپ‌پذیر دیگری بلعیده می‌شود. Tab، Enter و Esc از آنِ کادر گفتگو هستند. دو مکان‌نما از یکدیگر پیروی
می‌کنند، و خط روی صفحهٔ آینه‌شده هم چپ به راست می‌ماند.

## همچنین ببینید

- [`HexLine` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md)، [MaskedLine](masked-line.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
