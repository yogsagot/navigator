<!-- source: 5f9aca1879be -->
# TimeButton

Bir saat satırının yanındaki `▐↓▌` ve onun açtığı `TimePicker`: saatleri, dakikaları ve saniyeleri yan yana, her birinin üstünde ve altında bir ok bulunan küçük bir saat yüzü. Düğme satırını `time_format`'a göre okur, o saatte (ya da şimdiki saatte) açılır ve seçilen saati aynı yazımla geri yazar. Bir [TimeField](time-field.md), bir başlık, bir satır ve bu düğmenin bir aradaki hâlidir.

![Seçicisi 09:30:00'da açılmış bir saat satırı](../../en/widgets/shots/time-button.svg)

## İşaretleme dilinde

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

`link`, düğmenin okuduğu ve doldurduğu satırı adlandırır. Satırda Alt+Down, düğmeye bir tıklama gibi seçiciyi açar.

## Python'da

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

`button.open()` seçiciyi koddan açar; `TimePicker`'ı, ya da satır bir saat alamıyorsa `None` döndürür.

## TimePicker

| `TimePicker` özelliği | Varsayılan | Nedir |
|---|---|---|
| `values` | `(0, 0, 0)` | Saat, dakika ve saniye; her zaman 24 saat düzeninde. |
| `column` | `0` | Tuşların hangisini adımladığı: 0, 1 ya da 2. |
| `seconds` | `True` | Saniyelerin gösterilip adımlanıp adımlanmadığı. |
| `twelve` | `False` | Saatin 1'den 12'ye gösterilip gösterilmediği; sonda bir `am`/`pm` sütunuyla. |

Düğme `seconds` ve `twelve`'i biçiminden ayarlar: `%S` saniyeleri, `%p` `am`/`pm` sütununu gösterir.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `link` | `None` | Düğmenin okuduğu ve doldurduğu satır. |
| `time_format` | `"%H:%M:%S"` | Satırın bir saati nasıl yazdığı, `strftime`'ın yönergeleriyle. |

## Tuşlar

Satırda:

| Tuş | Ne yapar |
|---|---|
| Alt+Down | Seçiciyi açar |
| Up, Down | Saati metin imlecinin altındaki basamağa göre bir adım değiştirir |

Seçicide:

| Tuş | Ne yapar |
|---|---|
| Left, Right, Tab, Shift+Tab | Saati, dakikayı ya da saniyeyi seçer |
| Up, Down | Seçileni bir adımlar, başa sararak |
| PgUp, PgDn | Onu on adımlar |
| iki rakam | Onu ayarlar ve bir sonrakine geçer |
| N | Şimdi |
| A, P | 12 saatlik yüzde öğleden önce ya da öğleden sonra |
| Enter | Seçer: saat satıra yazılır |
| Esc | Kapatır, satırı olduğu gibi bırakır |

Bir sayıya tıklama onu seçer, `▲` ya da `▼`'ye tıklama onu adımlar ve bir sayının üzerinde fare tekerleği o sayıyı adımlar.

## Ayrıca bakınız

- [`TimeButton`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
