<!-- source: 3ba862d1356b -->
# HexLine

სხვა ხაზის ტექსტის ბაიტები თექვსმეტობითი წყვილების სახით, თექვსმეტობითად რედაქტირებადი: DOS Navigator-ის `THexLine`, რომელსაც მნახველის *პოვნა* ყუთი *საძიებელი* ველის ქვეშ ათავსებს. ის აჩვენებს და არედაქტირებს იმ [InputLine](input-line.md)-ის ტექსტს, რომელსაც მისი `link` ასახელებს; რომელიმეში აკრეფა ორივეს ცვლის.

![დიალოგური ფანჯარა ტექსტის ხაზით და მის ქვეშ იგივე ტექსტით თექვსმეტობითი ბაიტების სახით](../../en/widgets/shots/hex-line.svg)

## მარკირებაში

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

## Python-ში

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

`data` ბაიტებს ინახავს. ისინი ტექსტია `encoding`-ში, მაგრამ თექვსმეტობითმა რედაქტირებამ შეიძლება შექმნას ბაიტები, რომლებიც მასში ტექსტი არ არის (`FF` UTF-8-ში): `data` მათ ინახავს, ტექსტის ხაზი კი `U+FFFD`-ს აჩვენებს იმის ნაცვლად, რაც არ დეკოდირდება. წაიკითხეთ `data` და არა ტექსტი, როცა გჭირდებათ სწორედ ბაიტები.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `link` | `None` | `InputLine`, რომლის ტექსტსაც ეს აჩვენებს; მარკირებაში — `id` იმავე დოკუმენტიდან. |
| `encoding` | `"utf-8"` | როგორ არის ტექსტი ბაიტებად წარმოდგენილი. |
| `data` | `b""` | ბაიტები, ყოველ რედაქტირებაზე მთლიანად შეცვლილი. |
| `cursor` | `0` | ბაიტი, რომელზეც კურსორია. |
| `low` | `False` | არის თუ არა კურსორი ბაიტის უმცროს ნიბლზე. |

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| `0`-`9`, `A`-`F` | უფროსი ნიბლის, შემდეგ უმცროსის დაყენება, შემდეგ წინ გადასვლა; ბოლოს მიღმა ჯერ ბაიტი `00` ემატება |
| Left, Right | ნიბლით გადაადგილება |
| Backspace | წინა ბაიტის წაშლა (უმცროს ნიბლზე — კურსორის ქვეშ მყოფის) |
| Delete | კურსორის ქვეშ მყოფი ბაიტის წაშლა |
| Up | წინა მართვის ელემენტი, როგორც Shift+Tab |

ნებისმიერი სხვა ბეჭდვადი ღილაკი იგნორირდება. Tab, Enter და Esc დიალოგს ეკუთვნის. ორი კურსორი ერთმანეთს მიჰყვება, და ხაზი სარკისებურ ეკრანზეც მარცხნიდან მარჯვნივ რჩება.

## იხილეთ აგრეთვე

- [`HexLine` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
