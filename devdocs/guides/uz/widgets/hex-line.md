<!-- source: 3ba862d1356b -->
# HexLine

Boshqa satr matnining baytlari oʻn oltilik juftliklar sifatida, oʻn oltilikda tahrirlanadi: DOS Navigator dagi
`THexLine`, uni koʻruvchining *Topish* qutisi *Qidiriladigan* ostiga qoʻyadi. U `link` koʻrsatgan
[InputLine](input-line.md) matnini koʻrsatadi va tahrirlaydi; istalgan biriga yozish ikkalasini ham oʻzgartiradi.

![Matn satri va uning ostida oʻsha matn oʻn oltilik baytlar sifatida koʻrsatilgan muloqot oynasi](../../en/widgets/shots/hex-line.svg)

## Belgilashda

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

## Python da

<!-- shot: 54x13 -->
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

`data` baytlarni saqlaydi. Ular `encoding` dagi matn, ammo oʻn oltilik tahrir unda matn boʻlmagan baytlarni hosil
qilishi mumkin (UTF-8 da `FF`): `data` ularni saqlab qoladi, matn satri esa dekodlanmaydigan joyda `U+FFFD` ni
koʻrsatadi. Sizga aynan baytlar kerak boʻlsa, matnni emas, `data` ni oʻqing.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `link` | `None` | Matni shu yerda koʻrsatiladigan `InputLine`; belgilashda -- oʻsha hujjatdagi `id`. |
| `encoding` | `"utf-8"` | Matn baytlarda qanday kodlangan. |
| `data` | `b""` | Baytlar, har bir tahrirda butunlay almashtiriladi. |
| `cursor` | `0` | Kursor turgan bayt. |
| `low` | `False` | Kursor baytning kichik yarim baytidami. |

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| `0`-`9`, `A`-`F` | Avval katta yarim baytni, keyin kichigini oʻrnatadi, soʻng oldinga oʻtadi; oxiridan keyin avval `00` bayt qoʻshiladi |
| Left, Right | Bir yarim bayt siljiydi |
| Backspace | Oldingi baytni oʻchiradi (kichik yarim baytda boʻlsa, kursor ostidagisini) |
| Delete | Kursor ostidagi baytni oʻchiradi |
| Up | Oldingi boshqaruv elementi, Shift+Tab kabi |

Boshqa har qanday bosma belgi tugmasi yutib yuboriladi. Tab, Enter va Esc muloqot oynasiniki. Ikki kursor bir-biriga
ergashadi, satr esa koʻzgudagidek aks ettirilgan ekranda ham chapdan oʻngga qoladi.

## Shuningdek qarang

- [`HexLine` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
