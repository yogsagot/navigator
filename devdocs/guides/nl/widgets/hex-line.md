<!-- source: 3ba862d1356b -->
# HexLine

De bytes van de tekst van een andere regel als hexparen, bewerkt als hex: DOS Navigator's `THexLine`, die het
venster *Zoeken* van de viewer onder *Zoeken naar* plaatst. Hij toont en bewerkt de tekst van de
[InputLine](input-line.md) die zijn `link` noemt; typen in een van beide verandert ze allebei.

![Een dialoogvenster met een tekstregel en daaronder dezelfde tekst als hexbytes](../../en/widgets/shots/hex-line.svg)

## In opmaak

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

## In Python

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

`data` bevat de bytes. Ze zijn de tekst in `encoding`, maar een hexbewerking kan bytes maken die daarin geen tekst
zijn (`FF` in UTF-8): `data` houdt ze vast, en de tekstregel toont `U+FFFD` voor wat niet te decoderen is. Lees
`data`, niet de tekst, wanneer het u om de bytes gaat.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `link` | `None` | De `InputLine` waarvan dit de tekst toont; in opmaak een `id` uit hetzelfde document. |
| `encoding` | `"utf-8"` | Wat de tekst in bytes is. |
| `data` | `b""` | De bytes, bij elke bewerking in hun geheel vervangen. |
| `cursor` | `0` | De byte waarop de cursor staat. |
| `low` | `False` | Of de cursor op de lage nibble van de byte staat. |

## Toetsen

| Toets | Wat het doet |
|---|---|
| `0`-`9`, `A`-`F` | De hoge nibble instellen, dan de lage, dan verder; voorbij het einde wordt eerst een byte `00` toegevoegd |
| Left, Right | Een nibble verder |
| Backspace | De byte ervoor verwijderen (die onder de cursor, op zijn lage nibble) |
| Delete | De byte onder de cursor verwijderen |
| Up | Het vorige besturingselement, als Shift+Tab |

Elke andere afdrukbare toets wordt genegeerd. Tab, Enter en Esc zijn van het dialoogvenster. De twee cursors volgen
elkaar, en de regel blijft van links naar rechts op een gespiegeld scherm.

## Zie ook

- [`HexLine` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
