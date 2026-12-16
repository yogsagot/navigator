<!-- source: 6d035ea79436 -->
# RadioButtons

Сутуни интихобҳо, ки аз онҳо маҳз яке гирифта мешавад: `TRadioButtons`-и Turbo Vision. `value`-и он индекси банди гирифташуда аст. Ин [Cluster](cluster.md) аст, мисли [CheckBoxes](check-boxes.md).

![Се тугмаи радио дар равзанаи гуфтугӯ, дуюмӣ гирифташуда](../../en/widgets/shots/radio-buttons.svg)

## Дар нишонагузорӣ

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Дар Python

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Ҷавобро ҳамчун индекс ё ҳамчун навиштаҷоти он хонед:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `items` | `[]` | Навиштаҷот, ҳар кадом бо ҳарфи ихтиёрии `~A~`. |
| `value` | `0` | Индекси банди гирифташуда. |
| `sel` | `0` | Банде, ки клавиатура дар он аст; дар ин ҷо ҳаракат додани он бандро низ мегирад. |
| `enable_mask` | `-1` | Бандҳое, ки гирифтан мумкин аст, ҳар кадом як бит; бити тозашуда бандро хокистарӣ мекунад. |
| `tooltips` | `[]` | Маслиҳати ҳар банд, мувофиқи `items`. |
| `choice` | | Навиштаҷоти гирифташуда, бе нишонаи `~`-и он (танҳо барои хондан). |

Сатрҳое, ки аз `height` зиёданд, дар сутуни дигар идома меёбанд.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Up, Down, Home, End | Ҳаракат мекунад ва банди расидашударо мегирад |
| Left, Right | Сутуни навбатӣ, вақте ки якчандтоанд |
| Space | Бандро мегирад |
| Alt+ҳарф, ҳарф | Банди навиштаҷоташ ҳамон ҳарфро қайдкардаро мегирад |

Зер кардан банди зери нишондиҳандаро мегирад.

## Инчунин нигаред

- [`RadioButtons` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
