<!-- source: 2d50aa797923 -->
# DateButton

Tarix sətrinin yanındakı `▐↓▌` və onun açdığı `Calendar`: seçən kursoru olan Turbo Vision-un `TCalendarView`-u. Düymə öz sətrini `date_format`-a görə oxuyur, həmin gündə (və ya bu gün) açılır və seçilən günü eyni yazılışda geri yazır. [DateField](date-field.md) başlıq, sətir və bu düymənin birlikdə olanıdır.

![Təqvimi açılmış tarix sətri, 2026-cı ilin martı](../../en/widgets/shots/date-button.svg)

## Nişanlamada

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` düymənin oxuduğu və doldurduğu sətri adlandırır. Sətirdə Alt+Down təqvimi açır, düyməyə klik etdiyi kimi.

## Python-da

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` təqvimi koddan açır; `Calendar`-ı, sətir tarix qəbul edə bilmədikdə isə `None` qaytarır.

## Calendar

Təqvim bir ayı göstərir: yuxarı sətirdə iki ox arasında ay və il, həftə günlərinin adları, altı həftə və onların altında `date_format` ilə yazılmış kursorun altındakı gün — seçmənin yazacağı şey. Həftələr bazar ertəsindən başlayır (`first_weekday` və ya bütün təqvimlər üçün `CalendarView.default_first_weekday`). Aya və ya ilə klik onların siyahısını açır. `CalendarView` çərçivəsiz eyni tordur, öz pəncərəsi üçün.

| `CalendarView` xassəsi | Standart | Nədir |
|---|---|---|
| `day` | `2000-01-01` | Kursorun altındakı gün; göstərilən ay onun ayıdır. |
| `first_weekday` | `0` | Birinci sütunun həftə günü: 0 bazar ertəsi, 6 bazardır. |
| `date_format` | `""` | Həftələrin altındakı sətrin günü necə yazdığı; boşdursa, belə sətir yoxdur. |
| `system` | `"gregorian"` | Torun aid olduğu təqvim, `navml.calendars.SYSTEMS`-in açarı. |
| `label` | `""` | Həftələrin altındakı sətrin günü yazdığı təqvim. |
| `compact` | `False` | Yalnız ayın olan həftələri, yazılmış sətir düz onların altında. |

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `link` | `None` | Düymənin oxuduğu və doldurduğu sətir. |
| `date_format` | `"%d-%m-%Y"` | Sətrin tarixi necə yazdığı, `strftime`-ın direktivləri ilə. |

## Düymələr

Sətirdə:

| Düymə | Nə edir |
|---|---|
| Alt+Down | Təqvimi açır |
| Up, Down | Tarixi karetin altındakı mövqeyə görə dəyişir |

Təqvimdə:

| Düymə | Nə edir |
|---|---|
| Left, Right, Up, Down | Bir gün, bir həftə |
| PgUp, PgDn | Bir ay |
| Ctrl+PgUp, Ctrl+PgDn | Bir il |
| Home, End | Ayın ilk və son günü |
| T | Bu gün |
| M, Y | Ayların və ya illərin siyahısını açır |
| Tab, Shift+Tab | Günlər, ay və il arasında |
| Enter, Space | Günü seçir: o, sətrə yazılır |
| Esc | Bağlayır, sətri olduğu kimi saxlayır |

Günə klik onu seçir; oxa klik və ya təkər ayı dəyişir.

## Həmçinin baxın

- [`DateButton` kitabxana arayışında](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
