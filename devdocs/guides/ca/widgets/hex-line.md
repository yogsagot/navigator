<!-- source: 3ba862d1356b -->
# HexLine

Els bytes del text d'una altra línia com a parells hexadecimals, editats en hexadecimal: el `THexLine` de DOS
Navigator, que el quadre *Cerca* del visualitzador posa sota *Cerca*. Mostra i edita el text de la
[InputLine](input-line.md) que anomena el seu `link`; escriure en qualsevol de les dues canvia totes dues.

![Un quadre de diàleg amb una línia de text i, a sota, el mateix text com a bytes hexadecimals](../../en/widgets/shots/hex-line.svg)

## En marcatge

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

`data` conté els bytes. Són el text en `encoding`, però una edició hexadecimal pot crear bytes que no són text en
aquesta codificació (`FF` en UTF-8): `data` els conserva, i la línia de text mostra `U+FFFD` per al que no es pot
descodificar. Llegiu `data`, no el text, quan el que voleu són els bytes.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `link` | `None` | La `InputLine` el text de la qual mostra; en marcatge, un `id` del mateix document. |
| `encoding` | `"utf-8"` | Què és el text en bytes. |
| `data` | `b""` | Els bytes, substituïts sencers a cada edició. |
| `cursor` | `0` | El byte on és el cursor. |
| `low` | `False` | Si el cursor és al nibble baix del byte. |

## Tecles

| Tecla | Què fa |
|---|---|
| `0`-`9`, `A`-`F` | Fixa el nibble alt, després el baix, i avança; passat el final, primer s'hi afegeix un byte `00` |
| Left, Right | Avança o retrocedeix un nibble |
| Backspace | Suprimeix el byte anterior (el que hi ha sota el cursor, si és al nibble baix) |
| Delete | Suprimeix el byte que hi ha sota el cursor |
| Up | El control anterior, com Shift+Tab |

Qualsevol altra tecla imprimible s'ignora. Tab, Enter i Esc són del quadre de diàleg. Els dos cursors se segueixen
l'un a l'altre, i la línia continua d'esquerra a dreta en una pantalla emmirallada.

## Vegeu també

- [`HexLine` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
