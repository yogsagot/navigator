<!-- source: b17231b80132 -->
# Label

წარწერა, რომელიც მის გვერდით მდგომ მართვის ელემენტს ეკუთვნის: Turbo Vision-ის `TLabel`. მისი მონიშნული ასო, ან მასზე დაწკაპუნება, კლავიატურას გადაიტანს იმ მართვის ელემენტში, რომელსაც მისი `link` ასახელებს, და ის ნათდება, სანამ კლავიატურა იმ ელემენტშია.

![ორი ჭდე ორი შეყვანის ხაზის გვერდით დიალოგში](../../en/widgets/shots/label.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` იღებს `id`-ს იმავე დოკუმენტიდან. წარწერა და მისი ხაზი გვერდიგვერდ იმდენად ხშირია, რომ საკუთარი ვიჯეტი აქვს: [Field](field.md).

## Python-ში

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `text` | `""` | წარწერა, ერთი `~A~` მონაკვეთით, რომელიც აღნიშნავს ასოს, რომლითაც მას მიაღწევთ. |
| `align` | `"left"` | `left`, `center` ან `right`. |
| `link` | `None` | მართვის ელემენტი, რომელსაც ეს წარწერა ეკუთვნის; მარკირებაში — `id` იმავე დოკუმენტიდან. |

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Alt+ასო | კლავიატურას მიბმულ მართვის ელემენტში გადაიტანს; ასო ის არის, რომელსაც `~` აღნიშნავს |

ჭდეზე დაწკაპუნება იგივეს აკეთებს. თავად ჭდე კლავიატურას არასოდეს იღებს.

## იხილეთ აგრეთვე

- [`Label` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
