<!-- source: 36b89890519f -->
# MaskedField

Yan yana bir başlık ve bir [MaskedLine](masked-line.md): sabit yerlerde rakamlar ve başka hiçbir şey.
[Field](field.md)'ın biçimi, geçmiş düğmesi olmadan.

![Bir iletişim kutusunda saat tutan maskeli bir alan](../../en/widgets/shots/masked-field.svg)

## İşaretleme dilinde

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Python'da

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value`, içerideki satıra (`field.entry.value`) her iki yönde de ulaşır.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `value` | `""` | Satırdaki metin (`entry.value` değerinin takma adı). |
| `label_text` | `""` | Bir `~A~` parçası içeren başlık. |
| `label_width` | `12` | Satır başlamadan önce başlığın kapladığı sütunlar. |
| `mask` | `""` | Biçim: `9` bir rakamın yeri, başka her şey olduğu gibi yazılır. |
| `base` | `10` | Bir yerin hangi rakamları aldığı, `0` ile `base - 1` arası. |
| `page_keys` | `True` | PgUp ve PgDn'nin satırı onar onar adımlayıp adımlamadığı ya da dışarıya iletilip iletilmediği. |
| `key` | `""` | Alanlarını dolduran ve toplayan bir sayfa için, alanın adıyla neyi düzenlediği. |

Parçalarının id'leri vardır: `caption` (`Label`) ve `entry` (`MaskedLine`).

## Tuşlar

Alt+harf klavyeyi satıra koyar; diğer her tuş [MaskedLine](masked-line.md)'ınkidir.

## Ayrıca bakınız

- [`MaskedField`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
