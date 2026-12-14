<!-- source: 150e2eb92d86 -->
# Spacer

Boş alan: alanını arka planıyla dolduran ve başka hiçbir şey yapmayan bir widget. Bir yerleşimde kalan boşluğu alır
ve komşularını birbirinden uzaklaştırır. Burada bir düğme satırında *Help* düğmesini solda, *OK* ve *Cancel*
düğmelerini sağda tutuyor.

![Düğmeleri ayrı duran bir iletişim kutusu: solda Help, sağda OK ve Cancel](../../en/widgets/shots/spacer.svg)

## İşaretleme dilinde

Düğmeler genişliklerini (`basis`) ister ve kalandan pay istemez (`grow: 0`); boşluk öğesi hiçbir şey söylemez, bu
yüzden büyür.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Python'da

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Özellikler

Kendine ait hiçbiri yoktur. Çözümlenmiş stilinin arka planında çizilir, bu yüzden bir stil sayfası kuralı ya da bir
`inline_style` onu renklendirebilir; bir yerleşimde her alt öğenin aldığı `basis` ve `grow` ipuçlarını alır (aksi
belirtilmedikçe `grow` 1'dir).

`Spacer` yalnızca Python'da yazılmıştır: `render` metodu olan, işaretleme yarısı olmayan sıradan bir `Widget` alt
sınıfı. Yalnızca Python'dan oluşan bir bileşenin en küçük örneğidir.

## Ayrıca bakınız

- [`Spacer`, kütüphane başvurusunda](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Bileşenler](../08-components.md)
