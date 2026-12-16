<!-- source: 3ba862d1356b -->
# HexLine

Бајтите од текстот на друга линија како хексадецимални парови, уредувани како хексадецимални: `THexLine` на DOS
Navigator, која кутијата *Најди* на прегледувачот ја става под *Барај*. Го прикажува и уредува текстот на
[InputLine](input-line.md) што го именува нејзиниот `link`; пишувањето во која било од двете ги менува двете.

![Дијалог со линија за текст и, под неа, истиот текст како хексадецимални бајти](../../en/widgets/shots/hex-line.svg)

## Во јазикот за означување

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

## Во Python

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

`data` ги чува бајтите. Тие се текстот во `encoding`, но хексадецималното уредување може да направи бајти што не се
текст во неа (`FF` во UTF-8): `data` ги задржува, а линијата за текст прикажува `U+FFFD` за она што не може да се
декодира. Читајте `data`, а не текстот, кога ви требаат бајтите.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `link` | `None` | `InputLine` чиј текст го прикажува; во јазикот за означување, `id` од истиот документ. |
| `encoding` | `"utf-8"` | Каков е текстот во бајти. |
| `data` | `b""` | Бајтите, заменети во целост при секое уредување. |
| `cursor` | `0` | Бајтот на кој е курсорот. |
| `low` | `False` | Дали курсорот е на нискиот полубајт од бајтот. |

## Тастери

| Тастер | Што прави |
|---|---|
| `0`-`9`, `A`-`F` | Го поставува високиот полубајт, потоа нискиот, па продолжува понатаму; по крајот прво се додава бајт `00` |
| Left, Right | Се поместува за полубајт |
| Backspace | Го брише бајтот пред курсорот (оној под курсорот, ако е на нискиот полубајт) |
| Delete | Го брише бајтот под курсорот |
| Up | Претходната контрола, како Shift+Tab |

Секој друг тастер со знак за печатење се проголтува. Tab, Enter и Esc му припаѓаат на дијалогот. Двата курсори се
следат еден со друг, а линијата останува од лево кон десно на огледален екран.

## Видете исто така

- [`HexLine` во референцата за библиотеката](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
