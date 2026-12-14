<!-- source: 9e5d10a7bc22 -->
# GroupBox

İlgili denetim öğelerinin çevresinde başlıklı tek çizgili bir çerçeve; DOS Navigator'ın *Sistem bilgisi* kutularını çizdiği gibi: Turbo Vision'ın üst satırında bir etiket taşıyan çerçeveli görünümü. Klavyeyi hiçbir zaman almaz; içindeki denetim öğeleri alır.

![İki onay kutusunun çevresinde Options başlıklı bir grup kutusu](../../en/widgets/shots/group-box.svg)

## İşaretleme dilinde

Alt öğeler kutunun kendi koordinatlarında yerleştirilir; çerçeve her yanda dıştaki satırı ve sütunu alır, bu yüzden ilk boş hücre `x: 1`, `y: 1`'dir.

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

## Python'da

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

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `title` | `""` | Üst kenardaki başlık, iki hücre içeride, iki yanında birer boşlukla; bir `~A~` dizisi kısayol renginde çizilir. Boşsa başlık yoktur. |

| Stil özelliği | Varsayılan | Nedir |
|---|---|---|
| `border` | `single` | Çerçevenin karakterleri: kutu karakter takımlarından biri (`single`, `double`...). |

Parçaları `title` ve `shortcut`'tır; bir stil sayfası başlığı ve onun imli harfini bunlarla renklendirir.

## Ayrıca bakınız

- [`GroupBox`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stil sayfaları](../06-stylesheets.md)
