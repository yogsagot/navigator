<!-- source: 3ba862d1356b -->
# HexLine

Մեկ այլ տողի տեքստի բայթերը՝ որպես տասնվեցական զույգեր, խմբագրվող տասնվեցականով. DOS Navigator-ի `THexLine` դասը, որը դիտարկիչի *Գտնել* պատուհանը դնում է *Որոնել*-ի տակ։ Այն ցույց է տալիս և խմբագրում այն [InputLine](input-line.md)-ի տեքստը, որը նշում է իր `link`-ը. որևէ մեկում տպելը փոխում է երկուսն էլ։

![Երկխոսության պատուհան՝ տեքստային տողով, իսկ դրա տակ՝ նույն տեքստը տասնվեցական բայթերով](../../en/widgets/shots/hex-line.svg)

## Նշագրման մեջ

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

## Python-ում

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

`data`-ն պահում է բայթերը։ Դրանք տեքստն են `encoding`-ով, բայց տասնվեցական խմբագրումը կարող է ստեղծել բայթեր, որոնք դրանում տեքստ չեն (`FF`-ը UTF-8-ում). `data`-ն պահում է դրանք, իսկ տեքստային տողը ցույց է տալիս `U+FFFD` այն բանի փոխարեն, ինչը չի վերծանվում։ Կարդացեք `data`-ն, ոչ թե տեքստը, երբ ձեզ պետք են հենց բայթերը։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `link` | `None` | `InputLine`-ը, որի տեքստը սա ցույց է տալիս. նշագրման մեջ՝ նույն փաստաթղթի `id`։ |
| `encoding` | `"utf-8"` | Ինչպես է տեքստը ներկայացվում բայթերով։ |
| `data` | `b""` | Բայթերը, ամբողջությամբ փոխարինվող ամեն խմբագրման ժամանակ։ |
| `cursor` | `0` | Բայթը, որի վրա է կուրսորը։ |
| `low` | `False` | Արդյոք կուրսորը բայթի ցածր կիսաբայթի (nibble) վրա է։ |

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| `0`-`9`, `A`-`F` | Նշանակել բարձր կիսաբայթը, ապա ցածրը, ապա անցնել առաջ. վերջից այն կողմ նախ ավելացվում է `00` բայթ |
| Left, Right | Անցնել մեկ կիսաբայթով |
| Backspace | Ջնջել նախորդ բայթը (կուրսորի տակինը, եթե կուրսորը նրա ցածր կիսաբայթի վրա է) |
| Delete | Ջնջել կուրսորի տակի բայթը |
| Up | Նախորդ կառավարման տարրը, ինչպես Shift+Tab-ը |

Ցանկացած այլ տպվող ստեղն կլանվում է։ Tab-ը, Enter-ը և Esc-ը երկխոսության պատուհանինն են։ Երկու կուրսորները հետևում են միմյանց, և տողը հայելային էկրանին էլ մնում է ձախից աջ։

## Տե՛ս նաև

- [`HexLine` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
