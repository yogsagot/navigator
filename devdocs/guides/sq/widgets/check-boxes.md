<!-- source: ab11515117ab -->
# CheckBoxes

Një kolonë kutish të pavarura ndezur/fikur: `TCheckBoxes` i Turbo Vision. `value` i tij është një numër i vetëm, një
bit për çdo element, kështu që tri kuti me të parën dhe të fundit të shënuara lexohen `0b101`. Është një
[Cluster](cluster.md), ashtu si [RadioButtons](radio-buttons.md).

![Tri kuti zgjedhjeje në një kuti dialogu, e para dhe e fundit të shënuara, e mesmja e përzier](../../en/widgets/shots/check-boxes.svg)

## Në shënjim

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

Shënimet fillestare jepini nga Python, si numër: `dialog.options.value = 0b101`.

## Në Python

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

Lexojeni sipas bitit ose sipas titullit:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` e tregon një kuti si `[?]`, as e ndezur as e fikur: një kuti dialogu e vetme mbi disa gjëra që nuk përputhen.
Një bit i tillë është i fikur në `value`. Një shtypje e kalon në të ndezur; një bit në `tristate` mund të kthehet
përsëri te `[?]`.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `items` | `[]` | Titujt, secili me një shkronjë `~A~` opsionale. |
| `value` | `0` | Kutitë e shënuara, biti *i* për elementin *i*. |
| `mixed` | `0` | Kutitë që tregohen `[?]`. |
| `tristate` | `0` | Kutitë që një shtypje mund t'i kthejë te `[?]`. |
| `sel` | `0` | Elementi ku ndodhet tastiera; zhvendosja e tij nuk shënon asgjë. |
| `enable_mask` | `-1` | Elementet që mund të ndryshohen, një bit secili; një bit i pastruar e bën elementin gri. |
| `tooltips` | `[]` | Këshilla e çdo elementi, në përputhje me `items`. |
| `checked` | | Titujt e shënuar pa shenjat `~` (vetëm për lexim). |

Më shumë rreshta nga sa nxë `height` vazhdojnë në një kolonë tjetër. Shenjat ndjekin `--marks` të aplikacionit
(`[X]`, `[■]`...), ose vetinë e stilit `look`.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Up, Down, Home, End | Lëvizin ndërmjet elementeve |
| Left, Right | Kolona tjetër, kur ka disa |
| Space | Shënon ose heq shënimin e elementit |
| Alt+shkronja, shkronja | Shënon ose heq shënimin e elementit, titulli i të cilit e shënon atë shkronjë |

Një klikim shënon elementin nën treguesin e miut.

## Shihni edhe

- [`CheckBoxes` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
