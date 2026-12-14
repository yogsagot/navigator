<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` di samping baris tanggal, dan `Calendar` yang diturunkannya: `TCalendarView` milik Turbo Vision dengan kursor
yang memilih. Tombol ini membaca barisnya menurut `date_format`, terbuka pada hari itu (atau hari ini), dan menulis
kembali hari yang dipilih dengan ejaan yang sama. Sebuah [DateField](date-field.md) adalah keterangan, baris, dan
tombol ini dalam satu kesatuan.

![Baris tanggal dengan kalendernya diturunkan, pada Maret 2026](../../en/widgets/shots/date-button.svg)

## Dalam markup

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

`link` menyebutkan baris yang dibaca dan diisi oleh tombol. Alt+Down di dalam baris menurunkan kalender, sama seperti
klik pada tombolnya.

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

`button.open()` menurunkan kalender dari kode; ia mengembalikan `Calendar`, atau `None` bila baris itu tidak dapat
menerima tanggal.

## Calendar

Kalender menampilkan satu bulan: bulan dan tahun di antara dua panah di baris teratas, nama-nama hari, enam minggu,
dan di bawahnya hari di bawah kursor yang dieja dalam `date_format` -- yang akan ditulis bila dipilih. Minggu dimulai
pada hari Senin (`first_weekday`, atau `CalendarView.default_first_weekday` untuk setiap kalender). Klik pada bulan
atau tahun menurunkan daftarnya. `CalendarView` adalah kisi yang sama tanpa bingkai, untuk jendela tersendiri.

| Properti `CalendarView` | Bawaan | Artinya |
|---|---|---|
| `day` | `2000-01-01` | Hari di bawah kursor; bulan yang ditampilkan adalah bulannya. |
| `first_weekday` | `0` | Hari dalam minggu untuk kolom pertama: 0 adalah Senin, 6 adalah Minggu. |
| `date_format` | `""` | Cara baris di bawah minggu-minggu mengeja hari; jika kosong, baris itu tidak ada. |
| `system` | `"gregorian"` | Kalender yang dipakai kisi, sebuah kunci dari `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalender yang dipakai baris di bawah minggu-minggu untuk mengeja hari. |
| `compact` | `False` | Hanya minggu-minggu yang dimiliki bulan itu, dengan baris ejaan tepat di bawahnya. |

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `link` | `None` | Baris yang dibaca dan diisi oleh tombol. |
| `date_format` | `"%d-%m-%Y"` | Cara baris mengeja tanggal, dalam direktif `strftime`. |

## Tombol

Di dalam baris:

| Tombol | Fungsinya |
|---|---|
| Alt+Down | Menurunkan kalender |
| Up, Down | Mengubah tanggal menurut posisi di bawah caret |

Di dalam kalender:

| Tombol | Fungsinya |
|---|---|
| Left, Right, Up, Down | Satu hari, satu minggu |
| PgUp, PgDn | Satu bulan |
| Ctrl+PgUp, Ctrl+PgDn | Satu tahun |
| Home, End | Hari pertama dan terakhir bulan itu |
| T | Hari ini |
| M, Y | Menurunkan daftar bulan atau tahun |
| Tab, Shift+Tab | Berpindah antara hari, bulan dan tahun |
| Enter, Space | Memilih hari: hari itu masuk ke dalam baris |
| Esc | Menutup, membiarkan baris seperti semula |

Klik pada sebuah hari memilihnya; klik pada panah, atau roda mouse, mengganti bulan.

## Lihat juga

- [`DateButton` di referensi pustaka](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
