<!-- source: ab11515117ab -->
# CheckBoxes

Unha columna de caixas independentes de activado/desactivado: o `TCheckBoxes` de Turbo Vision. O seu `value` é un só
número, un bit por elemento, así que tres caixas coa primeira e a última marcadas len `0b101`. É un
[Cluster](cluster.md), como o son os [RadioButtons](radio-buttons.md).

![Tres caixas de verificación nunha caixa de diálogo, a primeira e a última marcadas, a do medio mesturada](../../en/widgets/shots/check-boxes.svg)

## En marcado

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

Inicialice as marcas desde Python, como un número: `dialog.options.value = 0b101`.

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

Léao de volta por bit ou por rótulo:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` mostra unha caixa como `[?]`, nin activada nin desactivada: unha caixa de diálogo sobre varias cousas que non
coinciden. Ese bit está desactivado en `value`. Premela pásaa a activada; un bit en `tristate` pode volver de novo a
`[?]`.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `items` | `[]` | Os rótulos, cada un cunha letra `~A~` opcional. |
| `value` | `0` | As caixas marcadas, o bit *i* para o elemento *i*. |
| `mixed` | `0` | As caixas que se mostran como `[?]`. |
| `tristate` | `0` | As caixas que unha pulsación pode devolver a `[?]`. |
| `sel` | `0` | O elemento no que está o teclado; movelo non marca nada. |
| `enable_mask` | `-1` | Os elementos que se poden cambiar, un bit cada un; un bit a cero pon o elemento en gris. |
| `tooltips` | `[]` | A axuda emerxente de cada elemento, á par de `items`. |
| `checked` | | Os rótulos marcados sen as súas marcas `~` (só lectura). |

As filas que non caben en `height` continúan noutra columna. As marcas seguen o `--marks` da aplicación (`[X]`,
`[■]`...), ou a propiedade de estilo `look`.

## Teclas

| Tecla | Que fai |
|---|---|
| Up, Down, Home, End | Moverse entre os elementos |
| Left, Right | A seguinte columna, cando hai varias |
| Space | Marcar ou desmarcar o elemento |
| Alt+letra, letra | Marcar ou desmarcar o elemento cuxo rótulo a resalta |

Un clic marca o elemento que hai baixo o punteiro.

## Vexa tamén

- [`CheckBoxes` na referencia da biblioteca](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
