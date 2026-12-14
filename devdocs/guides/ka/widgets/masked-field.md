<!-- source: 36b89890519f -->
# MaskedField

წარწერა და [MaskedLine](masked-line.md) გვერდიგვერდ: ციფრები ფიქსირებულ ადგილებზე და სხვა არაფერი.
[Field](field.md)-ის ფორმა, ისტორიის ღილაკის გარეშე.

![ნიღბიანი ველი დიალოგში, რომელშიც დრო წერია](../../en/widgets/shots/masked-field.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Python-ში

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` შიგნით მყოფ ხაზს (`field.entry.value`) ორივე მიმართულებით აღწევს.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `value` | `""` | ხაზის ტექსტი (`entry.value`-ის ფსევდონიმი). |
| `label_text` | `""` | წარწერა, ერთი `~A~` მონაკვეთით. |
| `label_width` | `12` | სვეტები, რომლებსაც წარწერა ხაზის დაწყებამდე იკავებს. |
| `mask` | `""` | ფორმა: `9` ციფრის ადგილია, ყველაფერი დანარჩენი — ლიტერალი. |
| `base` | `10` | რომელ ციფრებს იღებს ადგილი, `0`-დან `base - 1`-მდე. |
| `page_keys` | `True` | PgUp და PgDn ხაზს ათით ცვლიან, თუ გარეთ გადასცემენ. |
| `key` | `""` | რას არედაქტირებს ველი, სახელით, იმ გვერდისთვის, რომელიც თავის ველებს საწყის მნიშვნელობებს ანიჭებს და აგროვებს. |

მის ნაწილებს აქვთ id: `caption` (`Label`) და `entry` (`MaskedLine`).

## ღილაკები

Alt+ასო კლავიატურას ხაზზე გადაიტანს; ყველა სხვა ღილაკი [MaskedLine](masked-line.md)-ისაა.

## იხილეთ აგრეთვე

- [`MaskedField` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
