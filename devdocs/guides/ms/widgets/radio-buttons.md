<!-- source: 6d035ea79436 -->
# RadioButtons

Lajur pilihan yang tepat satu daripadanya diambil: `TRadioButtons` Turbo Vision. `value`nya ialah indeks pilihan yang diambil. Sebuah [Cluster](cluster.md), sama seperti [CheckBoxes](check-boxes.md).

![Tiga butang radio dalam kotak dialog, yang kedua diambil](../../en/widgets/shots/radio-buttons.svg)

## Dalam penanda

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

Baca jawapannya sebagai indeks atau sebagai kapsyennya:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `items` | `[]` | Kapsyen-kapsyen, setiap satu dengan huruf `~A~` pilihan. |
| `value` | `0` | Indeks item yang diambil. |
| `sel` | `0` | Item tempat papan kekunci berada; di sini menggerakkannya turut mengambil item itu. |
| `enable_mask` | `-1` | Item yang boleh diambil, satu bit setiap satu; bit yang dikosongkan mengelabukan item itu. |
| `tooltips` | `[]` | Petua alat setiap item, seiring dengan `items`. |
| `choice` | | Kapsyen yang diambil, tanpa tanda `~` (baca sahaja). |

Baris yang melebihi muatan `height` disambung dalam lajur lain.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Up, Down, Home, End | Bergerak, dan mengambil item yang dituju |
| Left, Right | Lajur seterusnya, apabila terdapat beberapa |
| Space | Mengambil item itu |
| Alt+huruf, huruf | Mengambil item yang kapsyennya menandakan huruf itu |

Klik mengambil item di bawah penuding.

## Lihat juga

- [`RadioButtons` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
