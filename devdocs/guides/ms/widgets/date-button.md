<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` di sebelah baris tarikh, dan `Calendar` yang dilungsurkannya: `TCalendarView` Turbo Vision dengan kursor yang memilih. Butang itu membaca barisnya mengikut `date_format`, dibuka pada hari itu (atau hari ini), dan menulis semula hari yang dipilih dalam ejaan yang sama. [DateField](date-field.md) ialah kapsyen, baris dan butang ini dalam satu.

![Baris tarikh dengan kalendarnya dilungsurkan, pada Mac 2026](../../en/widgets/shots/date-button.svg)

## Dalam penanda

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

`link` menamakan baris yang dibaca dan diisi oleh butang itu. Alt+Down dalam baris itu melungsurkan kalendar, sama seperti klik pada butang.

## Dalam Python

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

`button.open()` melungsurkan kalendar daripada kod; ia memulangkan `Calendar`, atau `None` apabila baris itu tidak dapat menerima tarikh.

## Calendar

Kalendar menunjukkan satu bulan: bulan dan tahun di antara dua anak panah pada baris atas, nama-nama hari dalam minggu, enam minggu, dan di bawahnya hari di bawah kursor yang dieja mengikut `date_format` -- apa yang akan ditulis apabila memilih. Minggu bermula pada hari Isnin (`first_weekday`, atau `CalendarView.default_first_weekday` bagi setiap kalendar). Klik pada bulan atau tahun melungsurkan senarainya. `CalendarView` ialah grid yang sama tanpa bingkai, untuk tetingkapnya sendiri.

| Sifat `CalendarView` | Lalai | Maksudnya |
|---|---|---|
| `day` | `2000-01-01` | Hari di bawah kursor; bulan yang ditunjukkan ialah bulannya. |
| `first_weekday` | `0` | Hari dalam minggu bagi lajur pertama: 0 ialah Isnin, 6 ialah Ahad. |
| `date_format` | `""` | Cara baris di bawah minggu-minggu itu mengeja hari; jika kosong, tiada baris sedemikian. |
| `system` | `"gregorian"` | Kalendar yang digunakan oleh grid, kunci dalam `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalendar yang digunakan oleh baris di bawah minggu-minggu itu untuk mengeja hari. |
| `compact` | `False` | Hanya minggu-minggu yang ada pada bulan itu, dengan baris ejaan betul-betul di bawahnya. |

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `link` | `None` | Baris yang dibaca dan diisi oleh butang itu. |
| `date_format` | `"%d-%m-%Y"` | Cara baris itu mengeja tarikh, dalam arahan format `strftime`. |

## Kekunci

Dalam baris:

| Kekunci | Fungsinya |
|---|---|
| Alt+Down | Melungsurkan kalendar |
| Up, Down | Mengubah tarikh mengikut bahagian di bawah caret |

Dalam kalendar:

| Kekunci | Fungsinya |
|---|---|
| Left, Right, Up, Down | Satu hari, satu minggu |
| PgUp, PgDn | Satu bulan |
| Ctrl+PgUp, Ctrl+PgDn | Satu tahun |
| Home, End | Hari pertama dan terakhir bulan itu |
| T | Hari ini |
| M, Y | Melungsurkan senarai bulan atau tahun |
| Tab, Shift+Tab | Antara hari, bulan dan tahun |
| Enter, Space | Memilih hari itu: ia dimasukkan ke dalam baris |
| Esc | Menutup, membiarkan baris itu seperti sebelumnya |

Klik pada sesuatu hari memilihnya; klik pada anak panah, atau roda tetikus, menukar bulan.

## Lihat juga

- [`DateButton` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
