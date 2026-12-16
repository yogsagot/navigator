<!-- source: 3ba862d1356b -->
# HexLine

Байтҳои матни сатри дигар ҳамчун ҷуфтҳои шонздаҳӣ, ки ҳамчун шонздаҳӣ таҳрир мешаванд: `THexLine`-и DOS Navigator,
ки қуттии *Ёфтан*-и намоишгар онро зери *Ҷустуҷӯи* мегузорад. Он матни [InputLine](input-line.md)-еро, ки `link`-и
он ном мебарад, нишон медиҳад ва таҳрир мекунад; навиштан дар ҳар кадоме аз онҳо ҳардуро тағйир медиҳад.

![Равзанаи гуфтугӯ бо сатри матн ва дар зери он ҳамон матн ҳамчун байтҳои шонздаҳӣ](../../en/widgets/shots/hex-line.svg)

## Дар нишонагузорӣ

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

## Дар Python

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

`data` байтҳоро нигоҳ медорад. Онҳо матн дар рамзгузории `encoding` мебошанд, аммо таҳрири шонздаҳӣ метавонад байтҳое
созад, ки дар он рамзгузорӣ матн нестанд (`FF` дар UTF-8): `data` онҳоро нигоҳ медорад, ва сатри матн барои он чи
рамзкушоӣ намешавад, `U+FFFD` нишон медиҳад. Вақте ки ба шумо худи байтҳо лозиманд, `data`-ро хонед, на матнро.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `link` | `None` | `InputLine`-е, ки ин виҷет матни онро нишон медиҳад; дар нишонагузорӣ `id`-е аз ҳамон ҳуҷҷат. |
| `encoding` | `"utf-8"` | Матн дар байтҳо чӣ гуна аст. |
| `data` | `b""` | Байтҳо, ки ҳангоми ҳар таҳрир пурра иваз мешаванд. |
| `cursor` | `0` | Байте, ки курсор дар он аст. |
| `low` | `False` | Оё курсор дар нимбайти поёнии байт аст. |

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| `0`-`9`, `A`-`F` | Нимбайти болоӣ, баъд поёниро муқаррар мекунад ва пеш меравад; пас аз охир аввал байти `00` илова мешавад |
| Left, Right | Як нимбайт ҳаракат мекунад |
| Backspace | Байти пешинро нест мекунад (дар нимбайти поёнӣ байти зери курсорро) |
| Delete | Байти зери курсорро нест мекунад |
| Up | Унсури идоракунии қаблӣ, мисли Shift+Tab |

Ҳар тугмаи чопшавандаи дигар фурӯ бурда мешавад. Tab, Enter ва Esc ба равзанаи гуфтугӯ тааллуқ доранд. Ду курсор аз
паи якдигар мераванд, ва сатр дар экрани оинавӣ низ аз чап ба рост мемонад.

## Инчунин нигаред

- [`HexLine` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
