<!-- source: ab11515117ab -->
# CheckBoxes

Isang column ng mga kahong bukas/sarado na hiwalay sa isa't isa: ang `TCheckBoxes` ng Turbo Vision. Ang `value` nito
ay iisang numero, isang bit bawat item, kaya ang tatlong kahon na may tsek ang una at huli ay nababasa bilang `0b101`.
Isang [Cluster](cluster.md), gaya ng [RadioButtons](radio-buttons.md).

![Tatlong check box sa isang dialog box, may tsek ang una at ang huli, halo ang nasa gitna](../../en/widgets/shots/check-boxes.svg)

## Sa markup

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

Itakda ang mga tsek mula sa Python, bilang numero: `dialog.options.value = 0b101`.

## Sa Python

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

Basahin ito pabalik ayon sa bit o ayon sa caption:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

Ipinapakita ng `mixed` ang isang kahon bilang `[?]`, hindi bukas at hindi sarado: iisang dialog box para sa ilang
bagay na hindi magkakatugma. Sarado ang ganoong bit sa `value`. Ang isang pindot ay ginagawa itong bukas; ang bit na
nasa `tristate` ay maaaring bumalik muli sa `[?]`.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `items` | `[]` | Ang mga caption, bawat isa ay may opsyonal na titik na `~A~`. |
| `value` | `0` | Ang mga kahong may tsek, bit *i* para sa item *i*. |
| `mixed` | `0` | Ang mga kahong ipinapakita bilang `[?]`. |
| `tristate` | `0` | Ang mga kahong maaaring ibalik ng pindot sa `[?]`. |
| `sel` | `0` | Ang item na kinaroroonan ng keyboard; walang nalalagyan ng tsek kapag inilipat ito. |
| `enable_mask` | `-1` | Ang mga item na maaaring baguhin, isang bit bawat isa; kapag inalis ang bit, naka-disable (kulay-abo) ang item. |
| `tooltips` | `[]` | Ang tooltip ng bawat item, kasabay ng `items`. |
| `checked` | | Ang mga caption na may tsek, wala ang kanilang mga markang `~` (read only). |

Ang mga hilerang higit sa kayang hawakan ng `height` ay nagpapatuloy sa isa pang column. Sinusunod ng mga marka ang
`--marks` ng application (`[X]`, `[■]`...), o ang style property na `look`.

## Mga key

| Key | Ginagawa nito |
|---|---|
| Up, Down, Home, End | Lumipat sa pagitan ng mga item |
| Left, Right | Ang susunod na column, kapag marami |
| Space | Lagyan o alisan ng tsek ang item |
| Alt+titik, titik | Lagyan o alisan ng tsek ang item na minamarkahan ng caption nito ang titik na iyon |

Ang pag-click ay naglalagay ng tsek sa item na nasa ilalim ng pointer ng mouse.

## Tingnan din

- [`CheckBoxes` sa sanggunian ng library](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
