<!-- source: 9e5d10a7bc22 -->
# GroupBox

Bingkai tunggal bertajuk di sekeliling kawalan yang berkaitan, seperti kotak yang dilukis oleh *Maklumat Sistem* DOS Navigator: paparan berbingkai Turbo Vision dengan label pada baris atasnya. Ia tidak pernah mengambil papan kekunci; kawalan di dalamnya yang mengambilnya.

![Kotak kumpulan bertajuk Options di sekeliling dua kotak semak](../../en/widgets/shots/group-box.svg)

## Dalam penanda

Anak-anaknya diletakkan dalam koordinat kotak itu sendiri; bingkai mengambil baris dan lajur paling luar pada setiap sisi, jadi sel bebas pertama ialah `x: 1`, `y: 1`.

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

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `title` | `""` | Kapsyen pada tepi atas, dua sel ke dalam, dengan satu ruang kosong di setiap sisi; larian `~A~` dilukis dalam warna pintasan. Kosong: tiada kapsyen. |

| Sifat gaya | Lalai | Maksudnya |
|---|---|---|
| `border` | `single` | Aksara bingkai: salah satu set aksara kotak (`single`, `double`...). |

Bahagiannya ialah `title` dan `shortcut`, supaya helaian gaya dapat mewarnakan kapsyen dan huruf bertandanya.

## Lihat juga

- [`GroupBox` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Helaian gaya](../06-stylesheets.md)
