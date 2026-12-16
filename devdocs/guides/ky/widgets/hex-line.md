<!-- source: 3ba862d1356b -->
# HexLine

Башка саптын текстинин байттары он алтылык жуптар катары, он алтылык түрдө түзөтүлөт: DOS Navigator'дун `THexLine` классы, аны көрүүчүнүн *Издөө* кутучасы *Изделүүчү* талаасынын астына коёт. Ал `link` атаган [InputLine](input-line.md) сабынын текстин көрсөтөт жана түзөтөт; кайсынысына жазсаңыз да экөө тең өзгөрөт.

![Текст сабы жана анын астында ошол эле текст он алтылык байттар катары көрсөтүлгөн диалог](../../en/widgets/shots/hex-line.svg)

## Белгилөөдө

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

## Python'до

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

`data` байттарды кармайт. Алар `encoding` боюнча текст, бирок он алтылык түзөтүү анда текст болбогон байттарды жасай алат (UTF-8'деги `FF`): `data` аларды сактайт, ал эми текст сабы декоддолбогон жерде `U+FFFD` көрсөтөт. Сизге байттар керек болсо, текстти эмес, `data` касиетин окуңуз.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `link` | `None` | Тексти ушул жерде көрсөтүлгөн `InputLine`; белгилөөдө ошол эле документтеги `id`. |
| `encoding` | `"utf-8"` | Текст байттарда кандай коддолгон. |
| `data` | `b""` | Байттар, ар бир түзөтүүдө толугу менен алмаштырылат. |
| `cursor` | `0` | Курсор турган байт. |
| `low` | `False` | Курсор байттын кичи жарымында (low nibble) турабы. |

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| `0`-`9`, `A`-`F` | Адегенде улуу жарымын, анан кичи жарымын коёт, анан алдыга жылат; аягынан ары адегенде `00` байты кошулат |
| Left, Right | Бир жарым байтка жылат |
| Backspace | Алдыңкы байтты өчүрөт (кичи жарымында турса, курсордун астындагыны) |
| Delete | Курсордун астындагы байтты өчүрөт |
| Up | Мурунку башкаруу элементи, Shift+Tab сыяктуу |

Башка ар кандай басылып чыгуучу баскыч эч нерсе кылбайт. Tab, Enter жана Esc диалогдуку. Эки курсор бири-бирин ээрчийт, ал эми сап күзгүдөй чагылдырылган экранда да солдон оңго калат.

## Ошондой эле караңыз

- [`HexLine` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
