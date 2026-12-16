<!-- source: 3ba862d1356b -->
# HexLine

Os bytes do texto doutra liña como parellas hexadecimais, editados en hexadecimal: o `THexLine` de DOS Navigator, que
a caixa *Buscar* do visor pon debaixo do campo *Buscar*. Mostra e edita o texto da [InputLine](input-line.md) que nomea o
seu `link`; escribir en calquera das dúas cambia ambas.

![Unha caixa de diálogo cunha liña de texto e, debaixo, o mesmo texto como bytes hexadecimais](../../en/widgets/shots/hex-line.svg)

## En marcado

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

`data` garda os bytes. Son o texto en `encoding`, pero unha edición hexadecimal pode crear bytes que non son texto
nesa codificación (`FF` en UTF-8): `data` consérvaos, e a liña de texto mostra `U+FFFD` no que non se poida
descodificar. Lea `data`, non o texto, cando o que quere son os bytes.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `link` | `None` | A `InputLine` cuxo texto mostra esta; no marcado, un `id` do mesmo documento. |
| `encoding` | `"utf-8"` | Como é o texto en bytes. |
| `data` | `b""` | Os bytes, substituídos enteiros en cada edición. |
| `cursor` | `0` | O byte no que está o cursor. |
| `low` | `False` | Se o cursor está no nibble baixo do byte. |

## Teclas

| Tecla | Que fai |
|---|---|
| `0`-`9`, `A`-`F` | Fixa o nibble alto, despois o baixo, e logo avanza; pasado o final engádese antes un byte `00` |
| Left, Right | Avanza ou retrocede un nibble |
| Backspace | Borra o byte anterior (o que está baixo o cursor, se está no seu nibble baixo) |
| Delete | Borra o byte baixo o cursor |
| Up | O control anterior, como Shift+Tab |

Calquera outra tecla imprimible descártase. Tab, Enter e Esc son da caixa de diálogo. Os dous cursores séguense o
un ao outro, e a liña segue de esquerda a dereita nunha pantalla en espello.

## Vexa tamén

- [`HexLine` na referencia da biblioteca](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
