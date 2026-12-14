<!-- source: ae6b7e0dd26f -->
# ButtonRow

İletişim kutusunun kendi düğme satırı: her düğme aynı genişlikte, aralarında iki hücre, ortalanmış. Bir iletişim
kutusunun aksi halde elle yerleştireceği düğmeleri yerleştiren bir [HorizontalLayout](horizontal-layout.md).

![Kendi üç düğmelik satırı olan bir iletişim kutusu: Replace, Skip ve Cancel](../../en/widgets/shots/button-row.svg)

## İşaretleme dilinde

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` iletişim kutusunun kendi OK ve Cancel düğmelerini kaldırır; `buttons_row` bunların yerine bu
düğmeleri listeler, böylece iletişim kutusunun kendi düğmeleri gibi sekme sırasında en sona gelirler.

## Python'da

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `button_width` | `11` | Her düğmeye verilen hücre sayısı (dokuzu yüz ve işaretler, biri gölge, biri boşluk); `0` her düğmeyi başlığına göre boyutlar. |
| `spacing` | `2` | İki düğme arasındaki hücre sayısı. |
| `justify` | `"center"` | Satırın nerede durduğu; hiçbir şey büyümez, bu yüzden düğmeler ortalanmış kalır. |

Aksi belirtilmedikçe satır iki satır yüksekliğindedir. Bir alt öğenin `style:` içindeki kendi `basis` (ve `grow`)
değeri `button_width` değerine üstün gelir; gizli bir düğme yerini bırakır, böylece kalanlar ortalanmış kalır.

## Ayrıca bakınız

- [`ButtonRow`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
