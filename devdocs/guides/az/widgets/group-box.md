<!-- source: 9e5d10a7bc22 -->
# GroupBox

Əlaqəli idarəetmə elementlərinin ətrafında başlıqlı tək çərçivə, DOS Navigator-un *Sistem məlumatı* öz qutularını
necə çəkirdisə elə: yuxarı xəttində yazısı olan Turbo Vision çərçivəli görünüşü. O, heç vaxt klaviaturanı götürmür;
içindəki idarəetmə elementləri götürür.

![İki seçim qutusunun ətrafında Options başlıqlı qrup qutusu](../../en/widgets/shots/group-box.svg)

## Nişanlamada

Uşaq elementlər qutunun öz koordinatlarında yerləşdirilir; çərçivə hər tərəfdə kənar sətri və sütunu tutur, buna
görə də ilk boş xana `x: 1`, `y: 1`-dir.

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

## Python-da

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

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `title` | `""` | Yuxarı kənardakı başlıq, iki xana içəridə, hər iki tərəfində boşluqla; `~A~` hissəsi qısayol rəngində çəkilir. Boş olduqda başlıq yoxdur. |

| Üslub xassəsi | Standart | Nədir |
|---|---|---|
| `border` | `single` | Çərçivənin simvolları: qutu simvol dəstlərindən biri (`single`, `double`...). |

Onun hissələri `title` və `shortcut`-dur ki, üslub cədvəli başlığı və onun işarələnmiş hərfini rəngləyə bilsin.

## Həmçinin baxın

- [`GroupBox` kitabxana arayışında](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Üslub cədvəlləri](../06-stylesheets.md)
