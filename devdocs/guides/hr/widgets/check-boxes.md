<!-- source: ab11515117ab -->
# CheckBoxes

Stupac neovisnih okvira za uključeno/isključeno: `TCheckBoxes` iz Turbo Visiona. Njegov `value` je jedan broj, po
jedan bit za svaku stavku, pa tri okvira od kojih su označeni prvi i posljednji daju `0b101`. To je
[Cluster](cluster.md), kao i [RadioButtons](radio-buttons.md).

![Tri potvrdna okvira u dijaloškom okviru, prvi i posljednji označeni, srednji neodređen](../../en/widgets/shots/check-boxes.svg)

## U označavanju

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

Oznake postavite iz Pythona, kao broj: `dialog.options.value = 0b101`.

## U Pythonu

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

Pročitajte ga po bitu ili po natpisu:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` prikazuje okvir kao `[?]`, ni uključen ni isključen: jedan dijaloški okvir nad nekoliko stvari koje se ne
slažu. Takav je bit u `value` isključen. Pritisak ga prebacuje u uključeno; bit u `tristate` može se ponovno vratiti
na `[?]`.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `items` | `[]` | Natpisi, svaki s neobaveznim slovom `~A~`. |
| `value` | `0` | Označeni okviri, bit *i* za stavku *i*. |
| `mixed` | `0` | Okviri prikazani kao `[?]`. |
| `tristate` | `0` | Okviri koje pritisak može vratiti na `[?]`. |
| `sel` | `0` | Stavka na kojoj je tipkovnica; pomicanje ne označava ništa. |
| `enable_mask` | `-1` | Stavke koje se mogu mijenjati, po jedan bit; obrisan bit zasivljuje stavku. |
| `tooltips` | `[]` | Savjet (tooltip) svake stavke, usklađen s `items`. |
| `checked` | | Označeni natpisi bez oznaka `~` (samo za čitanje). |

Redci kojih ima više nego što `height` prima nastavljaju se u sljedećem stupcu. Oznake slijede aplikacijin
`--marks` (`[X]`, `[■]`...) ili svojstvo stila `look`.

## Tipke

| Tipka | Što radi |
|---|---|
| Up, Down, Home, End | Pomiču između stavki |
| Left, Right | Sljedeći stupac, kad ih ima nekoliko |
| Space | Označava stavku ili uklanja oznaku |
| Alt+slovo, slovo | Označava stavku čiji natpis ima to slovo ili uklanja oznaku |

Klik označava stavku pod pokazivačem miša.

## Vidi također

- [`CheckBoxes` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
