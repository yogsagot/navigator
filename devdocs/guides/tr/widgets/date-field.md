<!-- source: 9a294b3f4fbf -->
# DateField

Bir başlık, bir tarih tutan satır ve içinden tarih seçilecek takvimi açan `▐↓▌` düğmesi: geçmiş düğmesi bir
[DateButton](date-button.md) olan bir [Field](field.md). Satır, rakamları `date_format` değerinin verdiği
yerlerde tutan bir [MaskedLine](masked-line.md)'dır.

![Bir iletişim kutusunda 15-03-2026 değerini tutan bir tarih alanı](../../en/widgets/shots/date-field.svg)

## İşaretleme dilinde

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

Bir [Field](field.md)'ın aksine `DateField`'ın kendine ait bir yüksekliği yoktur: `height: 1` yazın. `value`,
satırın `date_format` yazımındaki metnidir. Onu Python'dan doldurun (`dialog.due.value = "15-03-2026"`) ve aynı
yoldan geri okuyun; `datetime.datetime.strptime(value, format)` onu bir tarihe çevirir.

## Python'da

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `label_text` | `""` | Bir `~A~` parçası içeren başlık. |
| `label_width` | `12` | Satır başlamadan önce başlığın kaç sütun kapladığı. |
| `date_format` | `"%d-%m-%Y"` | Satırın bir tarihi nasıl yazdığı, `strftime` yönergeleriyle. |
| `value` | `""` | Satırdaki metin (`MaskedLine` öğesinin `value` değerinin takma adı). |

Alt öğelerinin id'leri vardır: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ve `picker`
([DateButton](date-button.md)).

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| rakamlar | Biçimin verdiği yerlerin üzerine yazılır |
| Up, Down | Tarihi metin imlecinin (caret) altındaki basamağa göre adımlar: bir ya da on gün, bir ya da on ay, bin yıla kadar bir yıl |
| Alt+Down | Takvimi açar |
| Alt+harf | Başlığın işaretli harfi satıra odak verir |

Adımlama bir takvimin yaptığı gibi taşır: `31-10-2026` ve bir gün `01-11-2026` eder.

## Ayrıca bakınız

- [`DateField`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
