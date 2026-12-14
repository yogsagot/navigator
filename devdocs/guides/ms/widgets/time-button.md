<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` di sebelah baris masa, dan `TimePicker` yang dilungsurkannya: muka jam kecil dengan jam, minit dan saat bersebelahan serta anak panah di atas dan di bawah setiap satu. Butang itu membaca barisnya mengikut `time_format`, dibuka pada masa itu (atau sekarang), dan menulis semula masa yang dipilih dalam ejaan yang sama. [TimeField](time-field.md) ialah kapsyen, baris dan butang ini dalam satu.

![Baris masa dengan pemilihnya dilungsurkan pada 09:30:00](../../en/widgets/shots/time-button.svg)

## Dalam penanda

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

`link` menamakan baris yang dibaca dan diisi oleh butang itu. Alt+Down dalam baris itu melungsurkan pemilih, sama seperti klik pada butang.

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

`button.open()` melungsurkan pemilih daripada kod; ia memulangkan `TimePicker`, atau `None` apabila baris itu tidak dapat menerima masa.

## TimePicker

| Sifat `TimePicker` | Lalai | Maksudnya |
|---|---|---|
| `values` | `(0, 0, 0)` | Jam, minit dan saat, sentiasa dalam format 24 jam. |
| `column` | `0` | Yang mana satu diubah oleh kekunci: 0, 1 atau 2. |
| `seconds` | `True` | Sama ada saat ditunjukkan dan diubah. |
| `twelve` | `False` | Sama ada jam ditunjukkan dari 1 hingga 12, dengan lajur `am`/`pm` di hujung. |

Butang itu menetapkan `seconds` dan `twelve` daripada formatnya: `%S` menunjukkan saat, `%p` lajur `am`/`pm`.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `link` | `None` | Baris yang dibaca dan diisi oleh butang itu. |
| `time_format` | `"%H:%M:%S"` | Cara baris itu mengeja masa, dalam arahan format `strftime`. |

## Kekunci

Dalam baris:

| Kekunci | Fungsinya |
|---|---|
| Alt+Down | Melungsurkan pemilih |
| Up, Down | Mengubah masa mengikut bahagian di bawah caret |

Dalam pemilih:

| Kekunci | Fungsinya |
|---|---|
| Left, Right, Tab, Shift+Tab | Memilih jam, minit atau saat |
| Up, Down | Mengubah yang dipilih sebanyak satu, berpusing semula |
| PgUp, PgDn | Mengubahnya sebanyak sepuluh |
| dua digit | Menetapkannya, dan beralih ke yang seterusnya |
| N | Sekarang |
| A, P | Pagi atau petang, pada muka 12 jam |
| Enter | Memilih: masa itu dimasukkan ke dalam baris |
| Esc | Menutup, membiarkan baris itu seperti sebelumnya |

Klik pada sesuatu nombor memilihnya, klik pada `▲` atau `▼` mengubahnya, dan roda tetikus di atas sesuatu nombor mengubah nombor itu.

## Lihat juga

- [`TimeButton` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
