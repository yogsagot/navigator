<!-- source: 6d035ea79436 -->
# RadioButtons

Satu kolom pilihan yang tepat satu di antaranya diambil: `TRadioButtons` milik Turbo Vision. `value`-nya adalah
indeks pilihan yang diambil. Sebuah [Cluster](cluster.md), seperti halnya [CheckBoxes](check-boxes.md).

![Tiga tombol radio dalam kotak dialog, yang kedua diambil](../../en/widgets/shots/radio-buttons.svg)

## Dalam markup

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

## Dalam Python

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

Bacalah jawabannya sebagai indeks atau sebagai keterangannya:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `items` | `[]` | Keterangan-keterangannya, masing-masing dengan huruf `~A~` opsional. |
| `value` | `0` | Indeks item yang diambil. |
| `sel` | `0` | Item tempat keyboard berada; di sini memindahkannya sekaligus mengambil item itu. |
| `enable_mask` | `-1` | Item yang dapat diambil, satu bit masing-masing; bit yang kosong membuat item kelabu. |
| `tooltips` | `[]` | Tooltip setiap item, seiring dengan `items`. |
| `choice` | | Keterangan yang diambil, tanpa tanda `~` (hanya baca). |

Baris yang melebihi `height` dilanjutkan di kolom berikutnya.

## Tombol

| Tombol | Fungsinya |
|---|---|
| Up, Down, Home, End | Bergerak, dan mengambil item yang dituju |
| Left, Right | Kolom berikutnya, jika ada beberapa |
| Space | Mengambil item |
| Alt+huruf, huruf | Mengambil item yang keterangannya menandai huruf itu |

Klik mengambil item di bawah penunjuk.

## Lihat juga

- [`RadioButtons` di referensi pustaka](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
