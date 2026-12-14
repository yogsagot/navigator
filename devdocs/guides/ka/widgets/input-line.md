<!-- source: c5da391243bf -->
# InputLine

რედაქტირებადი ტექსტის ერთი ხაზი ტექსტის კურსორით (caret): Turbo Vision-ის `TInputLine`. ჩვეულებრივ ის დიალოგში
დგას, ხშირად [Field](field.md)-ის შიგნით, რომელიც წარწერასა და ისტორიის ღილაკს ამატებს.

![შეყვანის ხაზი დიალოგში, რომელშიც წერია „readme.txt“](../../en/widgets/shots/input-line.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value`-ს საწყისი მნიშვნელობა ენიჭება, არასოდეს მიიბმება: ვიჯეტი მას ყოველ ღილაკზე დაჭერისას ანიჭებს. საწყისი
ტექსტი მიეცით Python-იდან (`dialog.new_name.value = "readme.txt"`) ან კონსტრუქტორის საკვანძო არგუმენტად.

## Python-ში

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

ტექსტი უკან წაიკითხეთ `accept()`-იდან ან მას შემდეგ, რაც დიალოგი პასუხს გასცემს: `name.value`.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `value` | `""` | ტექსტი. საწყისი მნიშვნელობა ენიჭება, არასოდეს მიიბმება. |
| `max_length` | `0` | ყველაზე გრძელი ტექსტი, რომელსაც იღებს; `0` — შეზღუდვის გარეშე. |
| `password` | `False` | ყოველ სიმბოლოს `*`-ად აჩვენებს და მისგან არაფერს აკოპირებს. |

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Left, Right, Home, End | ტექსტის კურსორის გადაადგილება; Ctrl+Left/Right — სიტყვებით; Shift-ით — მონიშვნა |
| Backspace, Delete | სიმბოლოს ან მონიშნულის წაშლა |
| Ctrl+Insert, Ctrl+C | მონიშნულის კოპირება |
| Shift+Insert, Ctrl+V | ჩასმა |
| Down | ისტორიის ჩამოშლა, როცა ხაზს ის აქვს |

დაჭერა ტექსტის კურსორს მაჩვენებლის ქვეშ სვამს, გადათრევა მონიშნავს, ხოლო ორმაგი დაწკაპუნება სიტყვას მონიშნავს.

## იხილეთ აგრეთვე

- [`InputLine` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
