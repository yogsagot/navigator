<!-- source: 3ba862d1356b -->
# HexLine

Байты текста другой строки в виде шестнадцатеричных пар, редактируемые как hex: `THexLine` из DOS Navigator, которую
окно *Поиск* просмотрщика ставит под *Искать текст*. Она показывает и редактирует текст той
[InputLine](input-line.md), которую называет её `link`; ввод в любой из них меняет обе.

![Диалог со строкой текста и под ней тот же текст в виде шестнадцатеричных байтов](../../en/widgets/shots/hex-line.svg)

## В разметке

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

## На Python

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

`data` хранит байты. Это текст в кодировке `encoding`, но правка в hex может дать байты, которые не являются текстом в
ней (`FF` в UTF-8): `data` их сохраняет, а текстовая строка показывает `U+FFFD` вместо того, что не декодируется.
Читайте `data`, а не текст, когда нужны именно байты.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `link` | `None` | `InputLine`, текст которой она показывает; в разметке — `id` из того же документа. |
| `encoding` | `"utf-8"` | Как текст представлен в байтах. |
| `data` | `b""` | Байты, заменяемые целиком при каждой правке. |
| `cursor` | `0` | Байт, на котором стоит курсор. |
| `low` | `False` | Стоит ли курсор на младшем полубайте. |

## Клавиши

| Клавиша | Что делает |
|---|---|
| `0`-`9`, `A`-`F` | Задать старший полубайт, затем младший, затем перейти дальше; за концом сначала добавляется байт `00` |
| Left, Right | Перейти на полубайт |
| Backspace | Удалить байт перед курсором (тот, что под курсором, если он на младшем полубайте) |
| Delete | Удалить байт под курсором |
| Up | Предыдущий элемент управления, как Shift+Tab |

Любая другая печатаемая клавиша поглощается. Tab, Enter и Esc принадлежат диалогу. Два курсора следуют друг за
другом, а на зеркальном экране строка остаётся слева направо.

## См. также

- [`HexLine` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
