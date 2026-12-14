<!-- source: 3ba862d1356b -->
# HexLine

Байти тексту іншого рядка у вигляді шістнадцяткових пар, що редагуються як шістнадцяткові: `THexLine` з DOS Navigator, який вікно *Пошук* переглядача розміщує під *Шукати*. Він показує й редагує текст [InputLine](input-line.md), названого в його `link`; введення в будь-якому з них змінює обидва.

![Діалог із текстовим рядком і під ним той самий текст як шістнадцяткові байти](../../en/widgets/shots/hex-line.svg)

## У розмітці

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

## У Python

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

`data` містить байти. Це текст у кодуванні `encoding`, але шістнадцяткове редагування може створити байти, які не є текстом у ньому (`FF` в UTF-8): `data` зберігає їх, а текстовий рядок показує `U+FFFD` на місці того, що не декодується. Читайте `data`, а не текст, коли вам потрібні саме байти.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `link` | `None` | `InputLine`, текст якого показує цей рядок; у розмітці — `id` з того самого документа. |
| `encoding` | `"utf-8"` | Яким є текст у байтах. |
| `data` | `b""` | Байти, що замінюються повністю при кожному редагуванні. |
| `cursor` | `0` | Байт, на якому курсор. |
| `low` | `False` | Чи курсор на молодшому півбайті. |

## Клавіші

| Клавіша | Що робить |
|---|---|
| `0`-`9`, `A`-`F` | Задати старший півбайт, потім молодший, потім перейти далі; за кінцем спершу додається байт `00` |
| Left, Right | Перейти на півбайт |
| Backspace | Видалити попередній байт (той, що під курсором, якщо курсор на молодшому півбайті) |
| Delete | Видалити байт під курсором |
| Up | Попередній елемент керування, як Shift+Tab |

Будь-яка інша друкована клавіша поглинається. Tab, Enter і Esc належать діалогу. Обидва курсори йдуть один за одним, а рядок лишається зліва направо на дзеркальному екрані.

## Див. також

- [`HexLine` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
