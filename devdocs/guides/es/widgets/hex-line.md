<!-- source: 3ba862d1356b -->
# HexLine

Los bytes del texto de otra línea como pares hexadecimales, editados en hexadecimal: el `THexLine` de DOS Navigator, que el cuadro *Buscar* del visor coloca bajo el campo *Buscar*. Muestra y edita el texto de la [InputLine](input-line.md) que nombra su `link`; escribir en cualquiera de las dos cambia ambas.

![Un cuadro de diálogo con una línea de texto y, debajo, el mismo texto en bytes hexadecimales](../../en/widgets/shots/hex-line.svg)

## En el marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## En Python

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` contiene los bytes. Son el texto en `encoding`, pero una edición hexadecimal puede producir bytes que no son texto en esa codificación (`FF` en UTF-8): `data` los conserva, y la línea de texto muestra `U+FFFD` en lo que no se puede decodificar. Lea `data`, no el texto, cuando lo que quiere son los bytes.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `link` | `None` | La `InputLine` cuyo texto muestra; en el marcado, un `id` del mismo documento. |
| `encoding` | `"utf-8"` | La codificación del texto en bytes. |
| `data` | `b""` | Los bytes, reemplazados enteros en cada edición. |
| `cursor` | `0` | El byte en el que está el cursor. |
| `low` | `False` | Si el cursor está en el nibble bajo del byte. |

## Teclas

| Tecla | Qué hace |
|---|---|
| `0`-`9`, `A`-`F` | Fija el nibble alto, luego el bajo, y avanza; pasado el final, primero se añade un byte `00` |
| Left, Right | Avanza o retrocede un nibble |
| Backspace | Borra el byte anterior (el que está bajo el cursor, si está en su nibble bajo) |
| Delete | Borra el byte bajo el cursor |
| Up | El control anterior, como Shift+Tab |

Cualquier otra tecla imprimible se descarta. Tab, Enter y Esc son del cuadro de diálogo. Los dos cursores se siguen mutuamente, y la línea se mantiene de izquierda a derecha en una pantalla reflejada.

## Véase también

- [`HexLine` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
