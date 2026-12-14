<!-- source: 2238d4e7a151 -->
# TimeField

Bir başlık, bir saat tutan bir satır ve içinden bir saat seçilecek kadranı açan `▐↓▌` düğmesi: bir
[Field](field.md), ancak geçmiş düğmesi bir [TimeButton](time-button.md). Satır, rakamları `time_format`'ın verdiği
yerlerde tutan bir [MaskedLine](masked-line.md)'dır.

![Bir iletişim kutusunda 09:30:00 tutan bir saat alanı](../../en/widgets/shots/time-field.svg)

## İşaretleme dilinde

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

Bir [DateField](date-field.md) gibi `TimeField`'ın da kendine ait bir yüksekliği yoktur: `height: 1` yazın. `value`,
satırın `time_format`'ın yazımındaki metnidir; alan kurulduktan sonra atayın.

12 saatlik bir biçim (`%I:%M %p`) `am`/`pm` ile okunur ve yazılır; `%S` içermeyen bir biçim saniyeleri kadrandan da
çıkarır.

## Python'da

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

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `label_text` | `""` | Tek bir `~A~` dizisiyle başlık. |
| `label_width` | `12` | Satır başlamadan önce başlığın kapladığı sütun sayısı. |
| `time_format` | `"%H:%M:%S"` | Satırın bir saati nasıl yazdığı, `strftime`'ın yönergeleriyle. |
| `value` | `""` | Satırdaki metin (`MaskedLine`'ının `value`'sunun takma adı). |

Alt öğelerinin kimlikleri vardır: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ve `picker`
([TimeButton](time-button.md)).

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| rakamlar | Biçimin verdiği yerlerin üzerine yazılır |
| Up, Down | Saati metin imlecinin (caret) altındaki basamak kadar ilerletir, günün etrafında başa sararak |
| Alt+Down | Saat kadranını açar |
| Alt+harf | Başlığın işaretli harfi satırı odaklar |

İlerletme bir saatin yaptığı gibi elde taşır: `23:59:30` artı bir dakika `00:00:30`'dur.

## Ayrıca bakınız

- [`TimeField`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
