<!-- source: 5f9aca1879be -->
# TimeButton

Vaxt sətrinin yanındakı `▐↓▌` və onun açdığı `TimePicker`: saatları, dəqiqələri və saniyələri yan-yana, hər birinin üstündə və altında oxu olan kiçik saat üzü. Düymə öz sətrini `time_format`-a görə oxuyur, həmin vaxtda (və ya indi) açılır və seçilən vaxtı eyni yazılışda geri yazır. [TimeField](time-field.md) başlıq, sətir və bu düymənin birlikdə olanıdır.

![Seçicisi 09:30:00-da açılmış vaxt sətri](../../en/widgets/shots/time-button.svg)

## Nişanlamada

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` düymənin oxuduğu və doldurduğu sətri adlandırır. Sətirdə Alt+Down seçicini açır, düyməyə klik etdiyi kimi.

## Python-da

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` seçicini koddan açır; `TimePicker`-i, sətir vaxt qəbul edə bilmədikdə isə `None` qaytarır.

## TimePicker

| `TimePicker` xassəsi | Standart | Nədir |
|---|---|---|
| `values` | `(0, 0, 0)` | Saatlar, dəqiqələr və saniyələr, həmişə 24 saatlıq. |
| `column` | `0` | Düymələrin hansını dəyişdiyi: 0, 1 və ya 2. |
| `seconds` | `True` | Saniyələrin göstərilib-göstərilmədiyi və dəyişdirilib-dəyişdirilmədiyi. |
| `twelve` | `False` | Saatın 1-dən 12-yə qədər, sonda `am`/`pm` sütunu ilə göstərilib-göstərilmədiyi. |

Düymə `seconds` və `twelve`-i öz formatından təyin edir: `%S` saniyələri, `%p` isə `am`/`pm` sütununu göstərir.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `link` | `None` | Düymənin oxuduğu və doldurduğu sətir. |
| `time_format` | `"%H:%M:%S"` | Sətrin vaxtı necə yazdığı, `strftime`-ın direktivləri ilə. |

## Düymələr

Sətirdə:

| Düymə | Nə edir |
|---|---|
| Alt+Down | Seçicini açır |
| Up, Down | Vaxtı karetin altındakı mövqeyə görə dəyişir |

Seçicidə:

| Düymə | Nə edir |
|---|---|
| Left, Right, Tab, Shift+Tab | Saatları, dəqiqələri və ya saniyələri seçir |
| Up, Down | Seçiləni bir vahid dəyişir, sonda başa qayıdır |
| PgUp, PgDn | Onu on vahid dəyişir |
| iki rəqəm | Onu təyin edir və növbətiyə keçir |
| N | İndi |
| A, P | 12 saatlıq üzdə səhər və ya günorta sonrası |
| Enter | Seçir: vaxt sətrə yazılır |
| Esc | Bağlayır, sətri olduğu kimi saxlayır |

Rəqəmə klik onu seçir, `▲` və ya `▼`-yə klik onu dəyişir, rəqəmin üzərində təkər isə həmin rəqəmi dəyişir.

## Həmçinin baxın

- [`TimeButton` kitabxana arayışında](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
