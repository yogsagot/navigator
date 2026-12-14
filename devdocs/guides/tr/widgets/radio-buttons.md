<!-- source: 6d035ea79436 -->
# RadioButtons

Tam olarak birinin seçildiği bir seçenekler sütunu: Turbo Vision'ın `TRadioButtons`'ı. `value`'su seçilenin
indeksidir. Bir [Cluster](cluster.md)'dır, tıpkı [CheckBoxes](check-boxes.md) gibi.

![Bir iletişim kutusunda, ikincisi seçili üç seçenek düğmesi](../../en/widgets/shots/radio-buttons.svg)

## İşaretleme dilinde

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python'da

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Yanıtı bir indeks olarak ya da başlığı olarak okuyun:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `items` | `[]` | Başlıklar, her biri isteğe bağlı bir `~A~` harfiyle. |
| `value` | `0` | Seçili öğenin indeksi. |
| `sel` | `0` | Klavyenin üzerinde olduğu öğe; burada onu hareket ettirmek öğeyi de seçer. |
| `enable_mask` | `-1` | Seçilebilen öğeler, her biri için bir bit; temizlenmiş bir bit öğeyi griler. |
| `tooltips` | `[]` | Her öğenin araç ipucu (tooltip), `items` ile aynı sırada. |
| `choice` | | Seçili başlık, `~` işareti olmadan (salt okunur). |

`height`'ın alabileceğinden fazla satır başka bir sütunda devam eder.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Up, Down, Home, End | Hareket eder ve varılan öğeyi seçer |
| Left, Right | Birden çok sütun olduğunda sonraki sütun |
| Space | Öğeyi seçer |
| Alt+harf, harf | Başlığı o harfi işaretleyen öğeyi seçer |

Bir tıklama işaretçinin altındaki öğeyi seçer.

## Ayrıca bakınız

- [`RadioButtons`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
