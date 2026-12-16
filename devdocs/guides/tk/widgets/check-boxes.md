<!-- source: ab11515117ab -->
# CheckBoxes

Biri-birine bagly bolmadyk ýakyp-öçürilýän gutulardan ybarat sütün: Turbo Vision-yň `TCheckBoxes`-y. Onuň `value`-sy bir san, her element üçin bir bit, şonuň üçin birinji we soňky belgilenen üç guty `0b101` bolup okalýar. [RadioButtons](radio-buttons.md) ýaly, ol hem [Cluster](cluster.md)-dyr.

![Dialog penjiresinde üç belgi gutusy: birinjisi we soňkusy belgilenen, ortadaky garyşyk](../../en/widgets/shots/check-boxes.svg)

## Belgilemede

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

Belgileri Python-dan san hökmünde başlangyç baha beriň: `dialog.options.value = 0b101`.

## Python-da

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

Ony bit boýunça ýa-da ýazgy boýunça yzyna okaň:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` gutyny `[?]` görnüşinde görkezýär, ne ýakyk, ne öçük: biri-birine gabat gelmeýän birnäçe zadyň üstündäki bir dialog penjiresi. Şeýle bit `value`-da öçükdir. Basmak ony ýakyk ýagdaýa geçirýär; `tristate`-däki bit ýene `[?]` ýagdaýyna gaýdyp gelip biler.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `items` | `[]` | Ýazgylar, her biri islege görä `~A~` harpy bilen. |
| `value` | `0` | Belgilenen gutular, *i* elementi üçin *i* biti. |
| `mixed` | `0` | `[?]` görnüşinde görkezilýän gutular. |
| `tristate` | `0` | Basmak arkaly `[?]` ýagdaýyna gaýtarylyp bilinýän gutular. |
| `sel` | `0` | Klawiaturanyň durýan elementi; ony süýşürmek hiç zady belgilemeýär. |
| `enable_mask` | `-1` | Üýtgedip bolýan elementler, her biri üçin bir bit; arassalanan bit elementi çal edýär. |
| `tooltips` | `[]` | Her elementiň maslahaty, `items` bilen deň tertipde. |
| `checked` | | Belgilenen ýazgylar, `~` belgileri bolmazdan (diňe okamak üçin). |

`height`-iň sygdyrýanyndan köp setirler başga bir sütünde dowam edýär. Belgiler programmanyň `--marks`-yna (`[X]`, `[■]`...) ýa-da `look` stil häsiýetine eýerýär.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Up, Down, Home, End | Elementleriň arasynda süýşýär |
| Left, Right | Birnäçe sütün bar bolsa, indiki sütün |
| Space | Elementi belgileýär ýa-da belgisini aýyrýar |
| Alt+harp, harp | Ýazgysy şol harpy belgileýän elementi belgileýär ýa-da belgisini aýyrýar |

Basmak syçan görkezijisiniň astyndaky elementi belgileýär.

## Şeýle hem serediň

- [`CheckBoxes` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
