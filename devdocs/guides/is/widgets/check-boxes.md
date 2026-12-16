<!-- source: ab11515117ab -->
# CheckBoxes

Dálkur óháðra gátreita sem hver er annaðhvort á eða af: `TCheckBoxes` úr Turbo Vision. `value` hans er ein tala, einn
biti fyrir hvert atriði, svo að þrír reitir þar sem hakað er við þann fyrsta og síðasta lesast sem `0b101`.
[Cluster](cluster.md), eins og [RadioButtons](radio-buttons.md).

![Þrír gátreitir í svarglugga, hakað við þann fyrsta og síðasta og sá í miðjunni blandaður](../../en/widgets/shots/check-boxes.svg)

## Í ívafi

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

Settu upphafsgildi hakanna úr Python, sem tölu: `dialog.options.value = 0b101`.

## Í Python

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

Lestu það til baka eftir bita eða eftir yfirskrift:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` sýnir reit sem `[?]`, hvorki á né af: einn svargluggi yfir mörgum hlutum sem eru ekki á einu máli. Slíkur
biti er af í `value`. Ýting færir hann á; biti í `tristate` getur aftur farið í `[?]`.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `items` | `[]` | Yfirskriftirnar, hver með valfrjálsum `~A~` staf. |
| `value` | `0` | Reitirnir sem hakað er við, biti *i* fyrir atriði *i*. |
| `mixed` | `0` | Reitirnir sem sýndir eru sem `[?]`. |
| `tristate` | `0` | Reitirnir sem ýting getur fært aftur í `[?]`. |
| `sel` | `0` | Atriðið sem lyklaborðið er á; að færa það hakar ekki við neitt. |
| `enable_mask` | `-1` | Atriðin sem má breyta, einn biti hvert; hreinsaður biti gerir atriðið grátt. |
| `tooltips` | `[]` | Ábending hvers atriðis, í takt við `items`. |
| `checked` | | Yfirskriftirnar sem hakað er við, án `~`-merkjanna (aðeins til lestrar). |

Fleiri raðir en `height` rúmar halda áfram í öðrum dálki. Merkin fylgja `--marks` forritsins (`[X]`, `[■]`...) eða
stíleiginleikanum `look`.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Up, Down, Home, End | Færa á milli atriðanna |
| Left, Right | Næsti dálkur, þegar þeir eru fleiri en einn |
| Space | Haka við atriðið eða taka hakið af |
| Alt+stafur, stafur | Haka við atriðið sem yfirskriftin merkir eða taka hakið af |

Smellur hakar við atriðið undir músarbendlinum.

## Sjá einnig

- [`CheckBoxes` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
