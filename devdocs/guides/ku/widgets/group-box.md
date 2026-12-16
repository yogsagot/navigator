<!-- source: 9e5d10a7bc22 -->
# GroupBox

Çarçoveyeke yekane bi sernav li dora kontrolên bi hev ve girêdayî, wek ku *Agahiya pergalê* ya DOS Navigator qutiyên
xwe xêz dikirin: dîmena bi çarçove ya Turbo Vision bi etîketekê li ser rêza wê ya jorîn. Ew qet klavyeyê nagire;
kontrolên di hundirê wê de digirin.

![Qutiyeke komê bi sernavê Options li dora du qutiyên nîşankirinê](../../en/widgets/shots/group-box.svg)

## Di nîşankirinê de

Zarok di koordînatên qutiyê bi xwe de têne danîn; çarçove rêz û stûna derve li her aliyekî digire, ji ber vê yekê
şaneya yekem a vala `x: 1`, `y: 1` e.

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

## Di Python-ê de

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

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `title` | `""` | Sernavê li ser qeraxa jorîn, du şane ber bi hundir, li her du aliyan valahiyek; beşeke `~A~` bi rengê bişkojka bilez tê xêz kirin. Vala: bê sernav. |

| Taybetmendiya şêwazê | Pêşdanasîn | Çi ye |
|---|---|---|
| `border` | `single` | Tîpên çarçoveyê: yek ji komên tîpên qutiyan (`single`, `double`...). |

Beşên wê `title` û `shortcut` in, da ku pelê şêwazan sernav û tîpa wê ya nîşankirî reng bike.

## Binêre jî

- [`GroupBox` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Pelên şêwazan](../06-stylesheets.md)
