<!-- source: ab11515117ab -->
# CheckBoxes

O coloană de casete de bifare independente, fiecare pornită sau oprită: `TCheckBoxes` din Turbo Vision. `value` este
un singur număr, un bit pentru fiecare element, astfel încât trei casete cu prima și ultima bifate dau `0b101`. Este un
[Cluster](cluster.md), ca și [RadioButtons](radio-buttons.md).

![Trei casete de bifare într-o casetă de dialog, prima și ultima bifate, cea din mijloc nedeterminată](../../en/widgets/shots/check-boxes.svg)

## În marcaj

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

Dați bifele inițiale din Python, ca număr: `dialog.options.value = 0b101`.

## În Python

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

Citiți rezultatul după bit sau după titlu:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` arată o casetă ca `[?]`, nici bifată, nici nebifată: o singură casetă de dialog pentru mai multe lucruri care nu
se potrivesc între ele. Un astfel de bit este oprit în `value`. O apăsare îl pornește; un bit din `tristate` poate
reveni din nou la `[?]`.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `items` | `[]` | Titlurile, fiecare cu o literă `~A~` opțională. |
| `value` | `0` | Casetele bifate, bitul *i* pentru elementul *i*. |
| `mixed` | `0` | Casetele afișate `[?]`. |
| `tristate` | `0` | Casetele pe care o apăsare le poate readuce la `[?]`. |
| `sel` | `0` | Elementul pe care se află tastatura; mutarea lui nu bifează nimic. |
| `enable_mask` | `-1` | Elementele care pot fi schimbate, câte un bit; un bit șters face elementul gri. |
| `tooltips` | `[]` | Indiciul (tooltip) fiecărui element, în pas cu `items`. |
| `checked` | | Titlurile bifate, fără marcajele `~` (doar citire). |

Rândurile care nu încap în `height` continuă într-o altă coloană. Marcajele urmează opțiunea `--marks` a aplicației
(`[X]`, `[■]`...) sau proprietatea de stil `look`.

## Taste

| Tastă | Ce face |
|---|---|
| Up, Down, Home, End | Mută între elemente |
| Left, Right | Coloana următoare, când sunt mai multe |
| Space | Bifează sau debifează elementul |
| Alt+literă, literă | Bifează sau debifează elementul al cărui titlu o marchează |

Un clic bifează elementul de sub indicator.

## Vedeți și

- [`CheckBoxes` în referința bibliotecii](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
