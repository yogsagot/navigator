<!-- source: ab11515117ab -->
# CheckBoxes

Stûnek ji qutiyên vekirî/girtî yên serbixwe: `TCheckBoxes`-a Turbo Vision. `value`-a wê yek hejmar e, ji her hêmanê
re bîtek, ji ber vê yekê sê qutiyên ku ya yekem û ya dawî nîşankirî ne `0b101` dixwînin. [Cluster](cluster.md)-ek
e, wek [RadioButtons](radio-buttons.md).

![Sê qutiyên nîşankirinê di diyalogekê de, ya yekem û ya dawî nîşankirî, ya navîn tevlihev](../../en/widgets/shots/check-boxes.svg)

## Di nîşankirinê de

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

Nîşanan ji Python-ê wek hejmarekê bide destpêkirin: `dialog.options.value = 0b101`.

## Di Python-ê de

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

Wê bi bîtê an bi sernavê paşde bixwîne:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` qutiyekê wek `[?]` nîşan dide, ne vekirî ne girtî: yek diyalog li ser çend tiştên ku li hev nakin. Bîteke wisa
di `value`-ê de girtî ye. Pêlekirinek wê vekirî dike; bîteke di `tristate`-ê de dikare dîsa vegere `[?]`.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `items` | `[]` | Sernav, her yek bi tîpeke `~A~` ya bijarte. |
| `value` | `0` | Qutiyên nîşankirî, bîta *i* ji bo hêmana *i*. |
| `mixed` | `0` | Qutiyên ku wek `[?]` têne nîşandan. |
| `tristate` | `0` | Qutiyên ku pêlekirinek dikare wan vegerîne `[?]`. |
| `sel` | `0` | Hêmana ku klavye li ser e; livandina wê tiştekî nîşan nake. |
| `enable_mask` | `-1` | Hêmanên ku dikarin werin guhertin, ji her yekê re bîtek; bîteke paqijkirî hêmanê gewr dike. |
| `tooltips` | `[]` | Şîreta her hêmanê, li gorî `items`. |
| `checked` | | Sernavên nîşankirî bê nîşanên wan ên `~` (tenê ji bo xwendinê). |

Rêzên ji yên ku `height` dihewîne zêdetir di stûneke din de berdewam dikin. Nîşan li gorî `--marks`-a sepanê
(`[X]`, `[■]`...) an taybetmendiya şêwazê `look` in.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Up, Down, Home, End | Di navbera hêmanan de diçe |
| Left, Right | Stûna din, dema çend stûn hebin |
| Space | Hêmanê nîşan dike an nîşanê jê radike |
| Alt+tîp, tîp | Hêmana ku sernavê wê ew tîp nîşan dike, nîşan dike an nîşanê jê radike |

Tikandinek hêmana di bin nîşankera mişkê de nîşan dike.

## Binêre jî

- [`CheckBoxes` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
