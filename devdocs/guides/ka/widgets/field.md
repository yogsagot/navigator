<!-- source: 42c4982f6bf9 -->
# Field

წარწერა და ხაზი, რომელსაც ის ასახელებს, გვერდიგვერდ, და არასავალდებულო ღილაკი `▐↓▌`, რომელიც ადრე აკრეფილ
ხაზებს ჩამოშლის: [Label](label.md), [InputLine](input-line.md) და [History](history-list.md) ღილაკი ერთ მწკრივში.
ასე ითხოვს დიალოგების უმეტესობა ტექსტის ერთ ხაზს.

![ორი ველი დიალოგში, პირველი ისტორიის ღილაკით](../../en/widgets/shots/field.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

ველი ერთი სტრიქონის სიმაღლისაა; ნუ დაწერთ `height: 1`. ერთი და იმავე `history_id`-ის ველებში აკრეფილ ხაზებს
ყველა მათგანი გთავაზობთ; OK ხაზს იმახსოვრებს, Cancel — არა.

## Python-ში

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` შიგნით მყოფ ხაზს (`field.entry.value`) ორივე მიმართულებით აღწევს; წაიკითხეთ ის `accept()`-იდან.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `value` | `""` | ხაზის ტექსტი (`entry.value`-ის ფსევდონიმი). |
| `label_text` | `""` | წარწერა, ერთი `~A~` მონაკვეთით. |
| `label_width` | `12` | სვეტები, რომლებსაც წარწერა ხაზის დაწყებამდე იკავებს. |
| `history_id` | `""` | ისტორია, რომელშიც ხაზი იმახსოვრებს; მისი დასახელება აჩენს ღილაკს `▐↓▌`, რომელიც სამ სვეტს იკავებს. |
| `choices` | `[]` | ფიქსირებული სია, რომელსაც ღილაკი ისტორიის ნაცვლად ჩამოშლის. |
| `key` | `""` | რას არედაქტირებს ველი, სახელით, იმ გვერდისთვის, რომელიც თავის ველებს საწყის მნიშვნელობებს ანიჭებს და აგროვებს. |

მის ნაწილებს აქვთ id: `caption` (`Label`), `entry` (`InputLine`) და `history` (ღილაკი).

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Alt+ასო | კლავიატურას ხაზზე გადაიტანს; ასო ის არის, რომელსაც წარწერა მონიშნავს |
| Down | ჩამოშლის ისტორიას ან არჩევანს |

ყველა სხვა ღილაკი [InputLine](input-line.md)-ისაა.

## იხილეთ აგრეთვე

- [`Field` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
