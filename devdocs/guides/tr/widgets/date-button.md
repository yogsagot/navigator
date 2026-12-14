<!-- source: 2d50aa797923 -->
# DateButton

Bir tarih satırının yanındaki `▐↓▌` ve onun açtığı `Calendar`: seçim yapan bir imleci olan Turbo Vision'ın `TCalendarView`'ı. Düğme satırını `date_format`'a göre okur, o günde (ya da bugünde) açılır ve seçilen günü aynı yazımla geri yazar. Bir [DateField](date-field.md), bir başlık, bir satır ve bu düğmenin bir aradaki hâlidir.

![Takvimi Mart 2026'da açılmış bir tarih satırı](../../en/widgets/shots/date-button.svg)

## İşaretleme dilinde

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

`link`, düğmenin okuduğu ve doldurduğu satırı adlandırır. Satırda Alt+Down, düğmeye bir tıklama gibi takvimi açar.

## Python'da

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

`button.open()` takvimi koddan açar; `Calendar`'ı, ya da satır bir tarih alamıyorsa `None` döndürür.

## Calendar

Takvim bir ay gösterir: üst satırda iki ok arasında ay ve yıl, hafta günlerinin adları, altı hafta ve bunların altında, imlecin altındaki günün `date_format` ile yazılışı -- seçmenin yazacağı şey. Haftalar pazartesi başlar (`first_weekday`, ya da her takvim için `CalendarView.default_first_weekday`). Aya ya da yıla bir tıklama bunların listesini açar. `CalendarView`, kendi penceresi için çerçevesiz aynı ızgaradır.

| `CalendarView` özelliği | Varsayılan | Nedir |
|---|---|---|
| `day` | `2000-01-01` | İmlecin altındaki gün; gösterilen ay onun ayıdır. |
| `first_weekday` | `0` | İlk sütunun hafta günü: 0 pazartesi, 6 pazar. |
| `date_format` | `""` | Haftaların altındaki satırın günü nasıl yazdığı; boşsa böyle bir satır olmaz. |
| `system` | `"gregorian"` | Izgaranın takvim sistemi, `navml.calendars.SYSTEMS`'in bir anahtarı. |
| `label` | `""` | Haftaların altındaki satırın günü hangi takvimde yazdığı. |
| `compact` | `False` | Yalnızca ayın sahip olduğu haftalar; yazılı satır hemen altlarında. |

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `link` | `None` | Düğmenin okuduğu ve doldurduğu satır. |
| `date_format` | `"%d-%m-%Y"` | Satırın bir tarihi nasıl yazdığı, `strftime`'ın yönergeleriyle. |

## Tuşlar

Satırda:

| Tuş | Ne yapar |
|---|---|
| Alt+Down | Takvimi açar |
| Up, Down | Tarihi metin imlecinin altındaki basamağa göre bir adım değiştirir |

Takvimde:

| Tuş | Ne yapar |
|---|---|
| Left, Right, Up, Down | Bir gün, bir hafta |
| PgUp, PgDn | Bir ay |
| Ctrl+PgUp, Ctrl+PgDn | Bir yıl |
| Home, End | Ayın ilk ve son günü |
| T | Bugün |
| M, Y | Ayların ya da yılların listesini açar |
| Tab, Shift+Tab | Günler, ay ve yıl arasında geçer |
| Enter, Space | Günü seçer: gün satıra yazılır |
| Esc | Kapatır, satırı olduğu gibi bırakır |

Bir güne tıklama onu seçer; bir oka tıklama ya da fare tekerleği ayı çevirir.

## Ayrıca bakınız

- [`DateButton`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
