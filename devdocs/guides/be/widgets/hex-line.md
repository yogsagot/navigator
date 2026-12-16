<!-- source: 3ba862d1356b -->
# HexLine

Байты тэксту іншага радка ў выглядзе шаснаццатковых пар, якія і рэдагуюцца ў шаснаццатковым выглядзе: `THexLine` з
DOS Navigator, які скрынка *Знайсці* праглядальніка ставіць пад *Шукаць*. Ён паказвае і рэдагуе тэкст
[InputLine](input-line.md), які называе яго `link`; набор у любым з іх мяняе абодва.

![Дыялог з тэкставым радком і пад ім той самы тэкст у выглядзе шаснаццатковых байтаў](../../en/widgets/shots/hex-line.svg)

## У разметцы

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

`data` захоўвае байты. Гэта тэкст у кадоўцы `encoding`, але шаснаццатковая праўка можа даць байты, якія ў ёй не
з'яўляюцца тэкстам (`FF` у UTF-8): `data` іх захоўвае, а тэкставы радок паказвае `U+FFFD` на месцы таго, што не
дэкадуецца. Калі вам патрэбныя менавіта байты, чытайце `data`, а не тэкст.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `link` | `None` | `InputLine`, тэкст якога паказвае гэты віджэт; у разметцы — `id` з таго самага дакумента. |
| `encoding` | `"utf-8"` | Якімі байтамі запісаны тэкст. |
| `data` | `b""` | Байты, якія замяняюцца цалкам пры кожнай праўцы. |
| `cursor` | `0` | Байт, на якім стаіць курсор. |
| `low` | `False` | Ці стаіць курсор на малодшым паўбайце. |

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| `0`-`9`, `A`-`F` | Задаць старэйшы паўбайт, потым малодшы, потым перайсці далей; за канцом спачатку дадаецца байт `00` |
| Left, Right | Перайсці на паўбайт |
| Backspace | Выдаліць байт перад курсорам (той, што пад курсорам, калі курсор на яго малодшым паўбайце) |
| Delete | Выдаліць байт пад курсорам |
| Up | Папярэдні элемент кіравання, як Shift+Tab |

Любая іншая клавіша друкаванага сімвала праглынаецца. Tab, Enter і Esc належаць дыялогу. Два курсоры ідуць адзін за
адным, а на люстраным экране радок застаецца злева направа.

## Глядзіце таксама

- [`HexLine` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
