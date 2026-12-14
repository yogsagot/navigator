<!-- source: 9e5d10a7bc22 -->
# GroupBox

Bingkai tunggal berjudul di sekeliling kontrol-kontrol yang berkaitan, seperti kotak-kotak yang digambar *Informasi
Sistem* DOS Navigator: tampilan berbingkai Turbo Vision dengan label di garis atasnya. Ia tidak pernah mengambil papan
ketik; kontrol di dalamnyalah yang mengambilnya.

![Kotak grup berjudul Options di sekeliling dua kotak centang](../../en/widgets/shots/group-box.svg)

## Dalam markup

Anak-anaknya ditempatkan dalam koordinat kotak itu sendiri; bingkai mengambil baris dan kolom terluar di setiap sisi,
sehingga sel bebas pertama adalah `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Dalam Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `title` | `""` | Keterangan di tepi atas, dua sel ke dalam, dengan satu spasi di kedua sisinya; bagian `~A~` digambar dengan warna pintasan. Kosong: tanpa keterangan. |

| Properti gaya | Bawaan | Artinya |
|---|---|---|
| `border` | `single` | Karakter bingkai: salah satu set karakter kotak (`single`, `double`...). |

Bagian (part)-nya adalah `title` dan `shortcut`, agar stylesheet dapat mewarnai keterangan dan huruf yang ditandainya.

## Lihat juga

- [`GroupBox` di referensi pustaka](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stylesheet](../06-stylesheets.md)
