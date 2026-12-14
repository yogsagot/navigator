<!-- source: 78e589ee2582 -->
# ProgressBar

İş yapıldıkça dolan bir çubuk: `total` içinden `value`, DOS Navigator'ın gösterge karakterleriyle çizilir; yapılan kısım için `█`, kalanı için `▒`. Onu yerleştiren ne kadar diyorsa o kadar uzundur; yanındaki yüzdeyi ya da sayıyı yazmak size kalır.

![Dosya kopyalayan bir iletişim kutusu: çubuğunun beşte ikisi dolu, altında %40](../../en/widgets/shots/progress-bar.svg)

## İşaretleme dilinde

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

`value` ve `total`'ı işi sayan şeye bağlayın; ikisinden biri değiştiğinde çubuk yeniden çizilir.

## Python'da

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Bir iş parçacığında (thread) yapılan iş, düz alanlara rapor verir; bunları `value`'ya döngü üzerinde kopyalayın (bir zamanlayıcıyla ya da gönderilen bir olayla), asla iş parçacığının kendisinden değil.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `value` | `0` | İşin ne kadar ilerlediği. |
| `total` | `0` | İşin nereye kadar gittiği. `0` ya da daha azı içinde hiçbir şey olmayan bir iştir ve bitmiş gösterilir. |
| `fraction` | hesaplanan | Ne kadarının yapıldığı, 0'dan 1'e. |
| `percent` | hesaplanan | Aşağı yuvarlanmış tam yüzde: yalnızca bittiğinde 100. |

| Stil özelliği | Varsayılan | Nedir |
|---|---|---|
| `chars` | `dos` | Karakterler: `dos` (`█▒`) ya da `ascii` (`#.`). |
| `::done` parçası | widget'ın stili | Yapılan kısım; bir stil sayfası onu kalanından ayrı renklendirebilsin diye. |

Yüksekliği varsayılan olarak bir satırdır. Kendi `tooltip`'i yoksa, fareyi üzerinde bekletmek tam olarak ne kadarının yapıldığını, neyin içinden yapıldığını ve ne kaldığını gösterir.

## Ayrıca bakınız

- [`ProgressBar`, kütüphane başvurusunda](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- Sonu kestirilemeyen işler için [Spinner](spinner.md)
- Bir iş parçacığından rapor vermek için [Olay döngüsü](../02-event-loop.md)
