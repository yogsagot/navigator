<!-- source: 2238d4e7a151 -->
# TimeField

წარწერა, ხაზი, რომელიც დროს შეიცავს, და ღილაკი `▐↓▌`, რომელიც ასარჩევად საათის ციფერბლატს ჩამოშლის: [Field](field.md), რომლის ისტორიის ღილაკიც [TimeButton](time-button.md)-ია. ხაზი არის [MaskedLine](masked-line.md) ციფრებით იმ ადგილებში, რომლებსაც მათ `time_format` აძლევს.

![დროის ველი მნიშვნელობით 09:30:00 დიალოგში](../../en/widgets/shots/time-field.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

[DateField](date-field.md)-ის მსგავსად, `TimeField`-ს საკუთარი სიმაღლე არ აქვს: დაწერეთ `height: 1`. `value` ხაზის ტექსტია `time_format`-ის ჩაწერით; დააყენეთ, როცა ველი უკვე აგებულია.

12-საათიანი ფორმატი (`%I:%M %p`) `am`/`pm`-ით იკითხება და იწერება; ფორმატი `%S`-ის გარეშე წამებს ციფერბლატიდანაც ტოვებს.

## Python-ში

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `label_text` | `""` | წარწერა, ერთი `~A~` მონაკვეთით. |
| `label_width` | `12` | რამდენ სვეტს იკავებს წარწერა ხაზის დაწყებამდე. |
| `time_format` | `"%H:%M:%S"` | როგორ წერს ხაზი დროს, `strftime`-ის დირექტივებით. |
| `value` | `""` | ხაზში არსებული ტექსტი (მისი `MaskedLine`-ის `value`-ს ფსევდონიმი). |

მის შვილებს id-ები აქვთ: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) და `picker` ([TimeButton](time-button.md)).

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| ციფრები | იკრიფება იმ ადგილებზე, რომლებსაც ფორმატი აძლევს |
| Up, Down | დროს ცვლის ტექსტის კურსორის (caret) ქვეშ მყოფი თანრიგით, დღის გარშემო წრიულად |
| Alt+Down | საათის ციფერბლატის ჩამოშლა |
| Alt+ასო | წარწერის გამოყოფილი ასო ხაზს აფოკუსირებს |

ცვლა საათივით გადადის: `23:59:30` პლუს ერთი წუთი არის `00:00:30`.

## იხილეთ აგრეთვე

- [`TimeField` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
