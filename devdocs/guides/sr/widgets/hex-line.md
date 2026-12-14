<!-- source: 3ba862d1356b -->
# HexLine

Бајтови текста другог реда као хексадецимални парови, уређивани као хексадецимални: `THexLine` из DOS Navigator-а,
који оквир прегледача *Тражи* ставља испод поља *Тражи*. Приказује и уређује текст [InputLine](input-line.md) који
именује његов `link`; куцање у било ком од њих мења оба.

![Дијалог са редом за текст и, испод њега, истим текстом као хексадецимални бајтови](../../en/widgets/shots/hex-line.svg)

## У означавању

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

## У Python-у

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

`data` држи бајтове. То је текст у кодирању `encoding`, али хексадецимална измена може да направи бајтове који у
њему нису текст (`FF` у UTF-8): `data` их чува, а ред за текст приказује `U+FFFD` за оно што се не може декодирати.
Читајте `data`, а не текст, када су вам потребни бајтови.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `link` | `None` | `InputLine` чији текст овај приказује; у означавању, `id` из истог документа. |
| `encoding` | `"utf-8"` | Какав је текст у бајтовима. |
| `data` | `b""` | Бајтови, замењени у целини при свакој измени. |
| `cursor` | `0` | Бајт на коме је курсор. |
| `low` | `False` | Да ли је курсор на нижој тетради бајта. |

## Тастери

| Тастер | Шта ради |
|---|---|
| `0`-`9`, `A`-`F` | Поставља вишу тетраду, па нижу, па иде даље; иза краја се прво додаје бајт `00` |
| Left, Right | Помера за једну тетраду |
| Backspace | Брише бајт испред (онај под курсором, када је на његовој нижој тетради) |
| Delete | Брише бајт под курсором |
| Up | Претходна контрола, као Shift+Tab |

Сваки други тастер са знаком се прогута. Tab, Enter и Esc припадају дијалогу. Два курсора прате један другог, а ред
остаје слева надесно на пресликаном екрану.

## Видети такође

- [`HexLine` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
