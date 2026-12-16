<!-- source: ab11515117ab -->
# CheckBoxes

Stuobs ar napasaškireigim īslāgšonys/izslāgšonys laukim: Turbo Vision `TCheckBoxes`. Juo `value` ir vīns skaitlis, pa bitam kotram elementam, tuo ka treis lauki, nu kurim atzeimāts pyrmais i pādejais, nūlasa `0b101`. Tys ir [Cluster](cluster.md), taipat kai [RadioButtons](radio-buttons.md).

![Treis atzeimes lauki dialogā, pyrmais i pādejais atzeimāti, vydejais jauktā stuovūklī](../../en/widgets/shots/check-boxes.svg)

## Īzeimēšonā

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

Atzeimes īstotit nu Python, kai skaitli: `dialog.options.value = 0b101`.

## Python kodā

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

Nūlasit juos atpakaļ pa bitam voi pa parakstam:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` ruoda lauku kai `[?]`, na īslāgtu, na izslāgtu: vīns dialogs par vairuokom lītom, kuruos nasaskan. Taids bits `value` ir izslāgts. Nūspīdīņs jū puorlik iz īslāgtu; bits, kurs ir `tristate`, var atsagrīzt iz `[?]` vēļreiz.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `items` | `[]` | Paraksti, kotrs ar napīcīšamu `~A~` burtu. |
| `value` | `0` | Atzeimātī lauki, bits *i* elementam *i*. |
| `mixed` | `0` | Lauki, kurus ruoda kai `[?]`. |
| `tristate` | `0` | Lauki, kurus nūspīdīņs var atgrīzt iz `[?]`. |
| `sel` | `0` | Elements, iz kura ir tastatura; juo puorvītuošona nikuo naatzeimoj. |
| `enable_mask` | `-1` | Elementi, kurus var maineit, pa bitam kotram; nūteireits bits padora elementu napīejamu (palāku). |
| `tooltips` | `[]` | Kotra elementa padūms, saskaņā ar `items`. |
| `checked` | | Atzeimātī paraksti bez `~` zeimem (viņ lasāms). |

Rindys, kuruos naīsavītoj `height`, turpynojās cytā stuobā. Atzeimis sekoj lītuotnis `--marks` (`[X]`, `[■]`...) voi stila eipašeibai `look`.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Up, Down, Home, End | Puorvītoj pa elementim |
| Left, Right | Nuokamais stuobs, kod jū ir vairuoki |
| Space | Atzeimoj voi nūjem atzeimi elementam |
| Alt+burts, burts | Atzeimoj voi nūjem atzeimi elementam, kura parakstā tys burts ir izcalts |

Klikšķs atzeimoj elementu zam pelis ruodeituoja.

## Verīs ari

- [`CheckBoxes` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
