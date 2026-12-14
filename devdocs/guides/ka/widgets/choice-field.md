<!-- source: 5cc31465d886 -->
# ChoiceField

წარწერა, [ChoiceLine](choice-line.md) და ღილაკი `▐↓▌`, რომელიც არჩევანს ჩამოშლის, ერთ სტრიქონში: [Field](field.md), რომლის მნიშვნელობა მხოლოდ ფიქსირებული სიიდან ერთ-ერთი შეიძლება იყოს. მხოლოდ მარკირებით შექმნილი, სამისგან შემდგარი `HorizontalLayout`.

![ორი არჩევის ველი დიალოგში, მფლობელი "root" და ჯგუფი "staff"](../../en/widgets/shots/choice-field.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Python-ში

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` და `choices` ხაზისა და ღილაკის თვისებების ფსევდონიმებია, ასე რომ, გამომძახებელი შიგნით არასოდეს წვდება: `dialog.owner.value`. ფსევდონიმი თავის სამიზნეს მხოლოდ მაშინ აღწევს, როცა ველმა თავისი შვილები ააგო, ამიტომ მიანიჭეთ ისინი ველის შექმნის შემდეგ და არა კონსტრუქტორის საკვანძო არგუმენტებად.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `label_text` | `""` | წარწერა, ერთი `~A~` ასოთი, რომელიც ფოკუსს ხაზზე გადაიტანს. |
| `label_width` | `12` | სვეტები, რომლებსაც წარწერა ხაზის წინ იკავებს. |
| `value` | `""` | ხაზში არსებული ტექსტი: ერთ-ერთი `choices`-დან, ან ის, რაც საწყის მნიშვნელობად მიენიჭა. |
| `choices` | `[]` | ის, რასაც ღილაკი ჩამოშლის. |
| `key` | `""` | რას არედაქტირებს, სახელით, გვერდისთვის, რომელიც თავის ველებს საწყის მნიშვნელობებს ანიჭებს და აგროვებს. |

ის ერთი სტრიქონის სიმაღლისაა; არ დაწეროთ მის ქვეშ `height: 1`. შვილებია `caption`, `entry` და `history`.

## ღილაკები

როგორც [ChoiceLine](choice-line.md)-ისა: ყველა ღილაკი, გარდა Tab, Shift+Tab, Esc, Up, Down და Alt+ასოსი, სიას ჩამოშლის, ხოლო ბეჭდვადი ღილაკი მასში ძებნასაც იწყებს. Alt და წარწერის ასო კლავიატურას ხაზში გადაიტანს.

## იხილეთ აგრეთვე

- [`ChoiceField` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
