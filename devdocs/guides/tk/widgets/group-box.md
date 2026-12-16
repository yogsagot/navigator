<!-- source: 9e5d10a7bc22 -->
# GroupBox

Biri-biri bilen baglanyşykly dolandyryş elementleriniň daşyndaky atly ýeke çarçuwa, DOS Navigator-yň *Ulgam barada maglumat* penjiresiniň öz gutularyny çyzyşy ýaly: ýokarky setirinde ýazgysy bolan Turbo Vision-yň çarçuwaly görnüşi. Ol hiç haçan klawiaturany almaýar; onuň içindäki dolandyryş elementleri alýar.

![Iki belgi gutusynyň daşyndaky Options atly topar gutusy](../../en/widgets/shots/group-box.svg)

## Belgilemede

Çagalar gutynyň öz koordinatalarynda ýerleşdirilýär; çarçuwa her tarapdaky daşky setiri we sütüni alýar, şonuň üçin birinji boş öýjük `x: 1`, `y: 1`.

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

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `title` | `""` | Ýokarky gyrada, iki öýjük içerde, iki tarapynda bir boşluk bilen ýazgy; `~A~` bölegi gysga ýol reňkinde çyzylýar. Boş: ýazgy ýok. |

| Stil häsiýeti | Adaty baha | Näme |
|---|---|---|
| `border` | `single` | Çarçuwanyň nyşanlary: guty nyşan toplumlarynyň biri (`single`, `double`...). |

Onuň bölekleri `title` we `shortcut`, stil tablisasy ýazgyny we onuň belgilenen harpyny reňklemek üçin.

## Şeýle hem serediň

- [`GroupBox` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stil tablisalary](../06-stylesheets.md)
