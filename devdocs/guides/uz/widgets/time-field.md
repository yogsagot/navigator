<!-- source: 2238d4e7a151 -->
# TimeField

Sarlavha, vaqtni saqlovchi satr va tanlash uchun soat siferblatini ochadigan `▐↓▌` tugmasi: bu
[Field](field.md), uning tarix tugmasi esa [TimeButton](time-button.md). Satr -- `time_format` belgilagan joylarda raqamlar turadigan
[MaskedLine](masked-line.md).

![Muloqot oynasida 09:30:00 ni saqlayotgan vaqt maydoni](../../en/widgets/shots/time-field.svg)

## Belgilashda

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

[DateField](date-field.md) kabi, `TimeField` ning ham oʻz balandligi yoʻq: `height: 1` deb yozing. `value` -- satr
matni, `time_format` belgilagan yozuvda; uni maydon qurilgandan keyin bering.

12 soatlik format (`%I:%M %p`) `am`/`pm` bilan oʻqiladi va yoziladi; `%S` siz format soniyalarni siferblatdan ham
chiqarib tashlaydi.

## Python da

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

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `label_text` | `""` | Bitta `~A~` boʻlagi bor sarlavha. |
| `label_width` | `12` | Satr boshlanishidan oldin sarlavha nechta ustun egallaydi. |
| `time_format` | `"%H:%M:%S"` | Satr vaqtni qanday yozadi, `strftime` direktivalarida. |
| `value` | `""` | Satrdagi matn (uning `MaskedLine` idagi `value` ning taxallusi). |

Uning bola vidjetlari id larga ega: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) va
`picker` ([TimeButton](time-button.md)).

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| raqamlar | Format ularga ajratgan joylar ustiga yoziladi |
| Up, Down | Vaqtni karet ostidagi xona boʻyicha bir qadam oʻzgartirish, sutka boʻylab aylanib |
| Alt+Down | Soat siferblatini ochish |
| Alt+harf | Sarlavhaning belgilangan harfi satrni fokuslaydi |

Qadam soatdagidek keyingi xonaga oʻtadi: `23:59:30` ga bir daqiqa qoʻshilsa, `00:00:30` boʻladi.

## Shuningdek qarang

- [`TimeField` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
