<!-- source: ab11515117ab -->
# CheckBoxes

Una columna de caselles independents d'activat/desactivat: el `TCheckBoxes` de Turbo Vision. El seu `value` és un sol
nombre, un bit per element, de manera que tres caselles amb la primera i l'última marcades donen `0b101`. És un
[Cluster](cluster.md), com ho són els [RadioButtons](radio-buttons.md).

![Tres caselles de selecció en un quadre de diàleg, la primera i l'última marcades, la del mig en estat mixt](../../en/widgets/shots/check-boxes.svg)

## En marcatge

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

Doneu les marques inicials des de Python, com a nombre: `dialog.options.value = 0b101`.

## En Python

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

Llegiu-lo per bit o per rètol:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` mostra una casella com a `[?]`, ni activada ni desactivada: un sol quadre de diàleg sobre diverses coses que
no coincideixen. Un bit així és desactivat a `value`. Una pulsació el passa a activat; un bit de `tristate` pot tornar
a `[?]` de nou.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `items` | `[]` | Els rètols, cadascun amb una lletra `~A~` opcional. |
| `value` | `0` | Les caselles marcades, el bit *i* per a l'element *i*. |
| `mixed` | `0` | Les caselles que es mostren com a `[?]`. |
| `tristate` | `0` | Les caselles que una pulsació pot tornar a `[?]`. |
| `sel` | `0` | L'element on és el teclat; moure'l no marca res. |
| `enable_mask` | `-1` | Els elements que es poden canviar, un bit per a cadascun; un bit a zero posa l'element en gris. |
| `tooltips` | `[]` | La indicació emergent de cada element, en paral·lel amb `items`. |
| `checked` | | Els rètols marcats sense les marques `~` (només lectura). |

Les files que no hi caben dins de `height` continuen en una altra columna. Les marques segueixen el `--marks` de
l'aplicació (`[X]`, `[■]`...) o la propietat d'estil `look`.

## Tecles

| Tecla | Què fa |
|---|---|
| Up, Down, Home, End | Es mou entre els elements |
| Left, Right | La columna següent, quan n'hi ha diverses |
| Space | Marca o desmarca l'element |
| Alt+lletra, lletra | Marca o desmarca l'element el rètol del qual la té marcada |

Un clic marca l'element que hi ha sota el punter.

## Vegeu també

- [`CheckBoxes` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
