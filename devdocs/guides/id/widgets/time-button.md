<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` di samping baris waktu, dan `TimePicker` yang diturunkannya: muka jam kecil dengan jam, menit dan detik
berdampingan serta panah di atas dan di bawah masing-masing. Tombol ini membaca barisnya menurut `time_format`,
terbuka pada waktu itu (atau sekarang), dan menulis kembali waktu yang dipilih dengan ejaan yang sama. Sebuah
[TimeField](time-field.md) adalah keterangan, baris, dan tombol ini dalam satu kesatuan.

![Baris waktu dengan pemilihnya diturunkan pada 09:30:00](../../en/widgets/shots/time-button.svg)

## Dalam markup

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

`link` menyebutkan baris yang dibaca dan diisi oleh tombol. Alt+Down di dalam baris menurunkan pemilih, sama seperti
klik pada tombolnya.

## Dalam Python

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

`button.open()` menurunkan pemilih dari kode; ia mengembalikan `TimePicker`, atau `None` bila baris itu tidak dapat
menerima waktu.

## TimePicker

| Properti `TimePicker` | Bawaan | Artinya |
|---|---|---|
| `values` | `(0, 0, 0)` | Jam, menit dan detik, selalu format 24 jam. |
| `column` | `0` | Yang mana di antaranya yang diubah tombol: 0, 1 atau 2. |
| `seconds` | `True` | Apakah detik ditampilkan dan diubah. |
| `twelve` | `False` | Apakah jam ditampilkan 1 sampai 12, dengan kolom `am`/`pm` di akhir. |

Tombol menyetel `seconds` dan `twelve` dari formatnya: `%S` menampilkan detik, `%p` kolom `am`/`pm`.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `link` | `None` | Baris yang dibaca dan diisi oleh tombol. |
| `time_format` | `"%H:%M:%S"` | Cara baris mengeja waktu, dalam direktif `strftime`. |

## Tombol

Di dalam baris:

| Tombol | Fungsinya |
|---|---|
| Alt+Down | Menurunkan pemilih |
| Up, Down | Mengubah waktu menurut posisi di bawah caret |

Di dalam pemilih:

| Tombol | Fungsinya |
|---|---|
| Left, Right, Tab, Shift+Tab | Memilih jam, menit atau detik |
| Up, Down | Mengubah yang dipilih satu langkah, berputar kembali |
| PgUp, PgDn | Mengubahnya sepuluh langkah |
| dua digit | Menyetelnya, lalu lanjut ke berikutnya |
| N | Sekarang |
| A, P | Pagi atau siang/sore, pada muka 12 jam |
| Enter | Memilih: waktu itu masuk ke dalam baris |
| Esc | Menutup, membiarkan baris seperti semula |

Klik pada sebuah angka memilihnya, klik pada `▲` atau `▼` mengubahnya, dan roda mouse di atas sebuah angka mengubah
angka itu.

## Lihat juga

- [`TimeButton` di referensi pustaka](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
