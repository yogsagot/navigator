<!-- source: 3ba862d1356b -->
# HexLine

Өөр мөрийн текстийн байтууд арван зургаатын хосоор, арван зургаатаар засагдана: DOS Navigator-ийн `THexLine`;
харагчийн *Олох* хайрцаг үүнийг *Хайх*-ийн доор байрлуулдаг. Энэ нь `link`-ийн нэрлэсэн [InputLine](input-line.md)-ий
текстийг харуулж, засна; аль нэгэнд нь бичвэл хоёулаа өөрчлөгдөнө.

![Текстийн мөр, доор нь ижил текст арван зургаатын байтаар бичигдсэн харилцах цонх](../../en/widgets/shots/hex-line.svg)

## Тэмдэглэгээнд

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

## Python-д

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

`data` байтуудыг агуулна. Эдгээр нь `encoding` дахь текст боловч арван зургаатын засвар тэр кодчилолд текст биш
байтуудыг үүсгэж болно (UTF-8 дахь `FF`): `data` тэдгээрийг хадгалж, текстийн мөр задрахгүй хэсгийн оронд `U+FFFD`-г
харуулна. Танд байтууд хэрэгтэй бол текстийг биш, `data`-г уншина уу.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `link` | `None` | Энэ нь текстийг нь харуулдаг `InputLine`; тэмдэглэгээнд ижил баримтын `id`. |
| `encoding` | `"utf-8"` | Текст байтаар юу болох. |
| `data` | `b""` | Байтууд, засвар бүрт бүхлээрээ солигдоно. |
| `cursor` | `0` | Курсор байгаа байт. |
| `low` | `False` | Курсор байтын доод хагас (nibble) дээр байгаа эсэх. |

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| `0`-`9`, `A`-`F` | Дээд хагасыг, дараа нь доод хагасыг тавьж, дараа нь урагшилна; төгсгөлөөс цааш бол эхлээд `00` байт нэмнэ |
| Left, Right | Нэг хагас байтаар алхана |
| Backspace | Өмнөх байтыг устгана (доод хагас дээр байвал курсорын доорхыг) |
| Delete | Курсорын доорх байтыг устгана |
| Up | Shift+Tab шиг өмнөх удирдлагын элемент |

Бусад хэвлэгдэх товчийг залгина. Tab, Enter ба Esc нь харилцах цонхных. Хоёр курсор бие биенээ дагах ба толин
тусгалаар эргүүлсэн дэлгэцэд ч мөр зүүнээс баруун тийш хэвээр үлдэнэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `HexLine`](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
