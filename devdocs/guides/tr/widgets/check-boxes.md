<!-- source: ab11515117ab -->
# CheckBoxes

Birbirinden bağımsız açık/kapalı kutulardan oluşan bir sütun: Turbo Vision'ın `TCheckBoxes`'ı. `value` değeri tek bir sayıdır, her öğe için bir bit; böylece ilki ve sonuncusu işaretli üç kutu `0b101` okunur. [RadioButtons](radio-buttons.md) gibi bir [Cluster](cluster.md)'dır.

![Bir iletişim kutusunda üç onay kutusu: ilki ve sonuncusu işaretli, ortadaki karışık](../../en/widgets/shots/check-boxes.svg)

## İşaretleme dilinde

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

İşaretleri Python'dan, bir sayı olarak verin: `dialog.options.value = 0b101`.

## Python'da

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Geri okumak bit bit ya da başlığa göre yapılır:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` bir kutuyu `[?]` olarak, ne açık ne kapalı gösterir: birbirini tutmayan birkaç şeyin üzerindeki tek bir iletişim kutusu için. Böyle bir bit `value` içinde kapalıdır. Bir basış onu açığa getirir; `tristate` içindeki bir bit yeniden `[?]` durumuna dönebilir.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `items` | `[]` | Başlıklar; her biri isteğe bağlı bir `~A~` harfiyle. |
| `value` | `0` | İşaretli kutular; *i* öğesi için *i* biti. |
| `mixed` | `0` | `[?]` olarak gösterilen kutular. |
| `tristate` | `0` | Bir basışın yeniden `[?]` durumuna getirebileceği kutular. |
| `sel` | `0` | Klavyenin üzerinde olduğu öğe; onu taşımak hiçbir şeyi işaretlemez. |
| `enable_mask` | `-1` | Değiştirilebilen öğeler, her biri için bir bit; temizlenmiş bir bit öğeyi soluklaştırır. |
| `tooltips` | `[]` | Her öğenin araç ipucu (tooltip), `items` ile aynı sırada. |
| `checked` | | İşaretli başlıklar, `~` imleri olmadan (salt okunur). |

`height`'in alabileceğinden fazla satır başka bir sütunda sürer. İmler uygulamanın `--marks` seçeneğini (`[X]`, `[■]`...) ya da `look` stil özelliğini izler.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Up, Down, Home, End | Öğeler arasında gezinir |
| Left, Right | Birden çok sütun varsa sonraki sütuna geçer |
| Space | Öğeyi işaretler ya da işaretini kaldırır |
| Alt+harf, harf | Başlığı o harfle imlenmiş öğeyi işaretler ya da işaretini kaldırır |

Bir tıklama işaretçinin altındaki öğeyi işaretler.

## Ayrıca bakınız

- [`CheckBoxes`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
