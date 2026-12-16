<!-- source: 9a294b3f4fbf -->
# DateField

Մակագրություն, ամսաթիվ պարունակող տող և `▐↓▌` կոճակ, որը բացում է օրացույց՝ ամսաթիվ ընտրելու համար. սա [Field](field.md) է, որի պատմության կոճակը [DateButton](date-button.md) է։ Տողը [MaskedLine](masked-line.md) է՝ թվանշաններով այն տեղերում, որոնք տալիս է `date_format`-ը։

![Ամսաթվի դաշտ երկխոսության պատուհանում՝ 15-03-2026 արժեքով](../../en/widgets/shots/date-field.svg)

## Նշագրման մեջ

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

Ի տարբերություն [Field](field.md)-ի, `DateField` դասը սեփական բարձրություն չունի. գրեք `height: 1`։ `value` հատկությունը տողի տեքստն է՝ `date_format`-ի գրելաձևով։ Սկզբնական արժեքը տվեք Python-ից (`dialog.due.value = "15-03-2026"`) և նույն կերպ էլ կարդացեք այն. `datetime.datetime.strptime(value, format)` կանչը այն վերածում է ամսաթվի։

## Python-ում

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

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `label_text` | `""` | Մակագրությունը՝ մեկ `~A~` հատվածով։ |
| `label_width` | `12` | Քանի սյունակ է զբաղեցնում մակագրությունը տողի սկսվելուց առաջ։ |
| `date_format` | `"%d-%m-%Y"` | Ինչպես է տողը գրում ամսաթիվը՝ `strftime`-ի դիրեկտիվներով։ |
| `value` | `""` | Տողի տեքստը (իր `MaskedLine`-ի `value`-ի այլանունը)։ |

Նրա զավակներն ունեն id-ներ. `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) և `picker` ([DateButton](date-button.md))։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| թվանշաններ | Գրվում են ձևաչափի տված տեղերում |
| Up, Down | Փոխում են ամսաթիվը տեքստային կուրսորի տակ գտնվող մասով. օր կամ տասը օր, ամիս կամ տասը ամիս, տարի՝ մինչև հազար տարի |
| Alt+Down | Բացում է օրացույցը |
| Alt+տառ | Մակագրության նշված տառը ֆոկուսը տալիս է տողին |

Փոփոխությունը փոխանցվում է այնպես, ինչպես օրացույցում. `31-10-2026` գումարած մեկ օրը տալիս է `01-11-2026`։

## Տե՛ս նաև

- [`DateField` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
