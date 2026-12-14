<!-- source: ab11515117ab -->
# CheckBoxes

Neatkarīgu ieslēdzamu un izslēdzamu rūtiņu kolonna: Turbo Vision `TCheckBoxes`. Tās `value` ir viens skaitlis, viens bits katram vienumam, tāpēc trīs rūtiņas, kurās atzīmēta pirmā un pēdējā, nolasās kā `0b101`. Tā ir [Cluster](cluster.md), tāpat kā [RadioButtons](radio-buttons.md).

![Trīs izvēles rūtiņas dialogā: pirmā un pēdējā atzīmēta, vidējā jaukta](../../en/widgets/shots/check-boxes.svg)

## Iezīmēšanā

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

Atzīmes no Python iestata kā skaitli: `dialog.options.value = 0b101`.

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

Nolasiet to atpakaļ pa bitiem vai pēc paraksta:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` rāda rūtiņu kā `[?]`, ne ieslēgtu, ne izslēgtu: viens dialogs pār vairākām lietām, kas nesaskan. Šāds bits `value` ir izslēgts. Nospiešana to pārslēdz uz ieslēgtu; bits, kas ir `tristate`, var atkal atgriezties pie `[?]`.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `items` | `[]` | Paraksti, katrs ar neobligātu burtu `~A~`. |
| `value` | `0` | Atzīmētās rūtiņas: bits *i* vienumam *i*. |
| `mixed` | `0` | Rūtiņas, kas rādītas kā `[?]`. |
| `tristate` | `0` | Rūtiņas, kuras nospiešana var atgriezt pie `[?]`. |
| `sel` | `0` | Vienums, pie kura ir tastatūra; tā pārvietošana neko neatzīmē. |
| `enable_mask` | `-1` | Vienumi, kurus var mainīt, katram viens bits; notīrīts bits vienumu padara pelēku. |
| `tooltips` | `[]` | Katra vienuma rīka padoms, atbilstoši `items`. |
| `checked` | | Atzīmēto vienumu paraksti bez `~` zīmēm (tikai lasāms). |

Rindas, kas neietilpst `height`, turpinās nākamajā kolonnā. Atzīmes seko lietotnes `--marks` (`[X]`, `[■]`...) vai stila īpašībai `look`.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Up, Down, Home, End | Pārvietojas starp vienumiem |
| Left, Right | Nākamā kolonna, ja to ir vairākas |
| Space | Atzīmē vai noņem atzīmi vienumam |
| Alt+burts, burts | Atzīmē vai noņem atzīmi vienumam, kura parakstā šis burts ir iezīmēts |

Klikšķis atzīmē vienumu zem peles rādītāja.

## Skatīt arī

- [`CheckBoxes` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
