<!-- source: 2238d4e7a151 -->
# TimeField

Մակագրություն, ժամ պահող տող և `▐↓▌` կոճակը, որը բացում է ժամացույցի թվատախտակ՝ դրանից ժամ ընտրելու համար. [Field](field.md), որի պատմության կոճակը [TimeButton](time-button.md) է։ Տողը [MaskedLine](masked-line.md) է՝ թվանշաններով այն տեղերում, որոնք տալիս է `time_format`-ը։

![Ժամի դաշտ՝ 09:30:00 արժեքով երկխոսության պատուհանում](../../en/widgets/shots/time-field.svg)

## Նշագրման մեջ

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

Ինչպես [DateField](date-field.md)-ը, `TimeField`-ը սեփական բարձրություն չունի. գրեք `height: 1`։ `value`-ն տողի տեքստն է՝ `time_format`-ի գրելաձևով. սահմանեք այն, երբ դաշտն արդեն կառուցված է։

12-ժամյա ձևաչափը (`%I:%M %p`) կարդացվում և գրվում է `am`/`pm`-ով. առանց `%S`-ի ձևաչափը վայրկյանները դուրս է թողնում նաև թվատախտակից։

## Python-ում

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

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `label_text` | `""` | Մակագրությունը՝ մեկ `~A~` հատվածով։ |
| `label_width` | `12` | Քանի սյունակ է զբաղեցնում մակագրությունը մինչև տողի սկիզբը։ |
| `time_format` | `"%H:%M:%S"` | Ինչպես է տողը գրում ժամը՝ `strftime`-ի դիրեկտիվներով։ |
| `value` | `""` | Տողի տեքստը (նրա `MaskedLine`-ի `value`-ի այլանունը)։ |

Նրա զավակներն ունեն id-ներ. `caption` ([Label](label.md)-ը), `entry` ([MaskedLine](masked-line.md)-ը) և `picker` ([TimeButton](time-button.md)-ը)։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| թվանշաններ | Մուտքագրվում են ձևաչափի տված տեղերի վրայով |
| Up, Down | Փոխել ժամը տեքստային կուրսորի (caret) տակի դիրքով՝ շրջանաձև պտտվելով օրվա սահմաններում |
| Alt+Down | Բացել ժամացույցի թվատախտակը |
| Alt+տառ | Մակագրության նշված տառը ֆոկուսը տալիս է տողին |

Քայլերը փոխանցում են այնպես, ինչպես ժամացույցը. `23:59:30`-ը և մեկ րոպեն տալիս են `00:00:30`։

## Տե՛ս նաև

- [`TimeField` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
