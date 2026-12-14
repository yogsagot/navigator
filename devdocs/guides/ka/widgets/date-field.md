<!-- source: 9a294b3f4fbf -->
# DateField

წარწერა, თარიღის შემცველი ხაზი და ღილაკი `▐↓▌`, რომელიც თარიღის ასარჩევად კალენდარს ჩამოშლის: ეს არის
[Field](field.md), რომლის ისტორიის ღილაკი არის [DateButton](date-button.md). ხაზი არის [MaskedLine](masked-line.md),
რომელშიც ციფრები იმ ადგილებზე დგას, სადაც მათ `date_format` ათავსებს.

![თარიღის ველი მნიშვნელობით 15-03-2026 დიალოგში](../../en/widgets/shots/date-field.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

[Field](field.md)-ისგან განსხვავებით, `DateField`-ს საკუთარი სიმაღლე არ აქვს: დაწერეთ `height: 1`. `value` არის
ხაზის ტექსტი, ისე დაწერილი, როგორც `date_format` წერს. მიანიჭეთ საწყისი მნიშვნელობა Python-იდან
(`dialog.due.value = "15-03-2026"`) და იმავე გზით წაიკითხეთ; `datetime.datetime.strptime(value, format)` მას თარიღად
აქცევს.

## Python-ში

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `label_text` | `""` | წარწერა, ერთი `~A~` მონაკვეთით. |
| `label_width` | `12` | რამდენ სვეტს იკავებს წარწერა ხაზის დაწყებამდე. |
| `date_format` | `"%d-%m-%Y"` | როგორ წერს ხაზი თარიღს, `strftime`-ის დირექტივებით. |
| `value` | `""` | ხაზის ტექსტი (მისი `MaskedLine`-ის `value`-ის ფსევდონიმი). |

მის შვილებს აქვთ id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) და `picker`
([DateButton](date-button.md)).

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| ციფრები | იკრიფება იმ ადგილებზე, რომლებსაც ფორმატი მათ აძლევს |
| Up, Down | ცვლის თარიღს ტექსტის კურსორის (caret) ქვეშ მყოფი ადგილის მიხედვით: დღით ან ათი დღით, თვით ან ათი თვით, წლით ათასამდე |
| Alt+Down | კალენდრის ჩამოშლა |
| Alt+ასო | წარწერის მონიშნული ასო ფოკუსს ხაზზე გადაიტანს |

ცვლა გადადის შემდეგ ერთეულზე ისე, როგორც კალენდარში: `31-10-2026` პლუს ერთი დღე არის `01-11-2026`.

## იხილეთ აგრეთვე

- [`DateField` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
