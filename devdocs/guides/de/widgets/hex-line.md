<!-- source: 3ba862d1356b -->
# HexLine

Die Bytes des Textes einer anderen Zeile als Hex-Paare, als Hex bearbeitet: DOS Navigators `THexLine`, die das
Kästchen *Suchen* des Betrachters unter *Suchen nach* setzt. Sie zeigt und bearbeitet den Text der
[InputLine](input-line.md), die ihr `link` nennt; Tippen in einer der beiden ändert beide.

![Ein Dialog mit einer Textzeile und darunter demselben Text als Hex-Bytes](../../en/widgets/shots/hex-line.svg)

## In Markup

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

`data` enthält die Bytes. Sie sind der Text in `encoding`, aber eine Hex-Bearbeitung kann Bytes erzeugen, die darin
kein Text sind (`FF` in UTF-8): `data` behält sie, und die Textzeile zeigt `U+FFFD` für das, was sich nicht
dekodieren lässt. Lesen Sie `data`, nicht den Text, wenn Sie die Bytes wollen.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `link` | `None` | Die `InputLine`, deren Text diese zeigt; im Markup eine `id` aus demselben Dokument. |
| `encoding` | `"utf-8"` | Welche Bytes der Text ist. |
| `data` | `b""` | Die Bytes, bei jeder Bearbeitung als Ganzes ersetzt. |
| `cursor` | `0` | Das Byte, auf dem der Cursor steht. |
| `low` | `False` | Ob der Cursor auf dem niederwertigen Halbbyte des Bytes steht. |

## Tasten

| Taste | Wirkung |
|---|---|
| `0`-`9`, `A`-`F` | Das höherwertige Halbbyte setzen, dann das niederwertige, dann weiter; hinter dem Ende wird zuerst ein Byte `00` angefügt |
| Left, Right | Um ein Halbbyte weiter |
| Backspace | Das Byte davor löschen (das unter dem Cursor, wenn er auf dessen niederwertigem Halbbyte steht) |
| Delete | Das Byte unter dem Cursor löschen |
| Up | Das vorige Steuerelement, wie Shift+Tab |

Jede andere druckbare Taste wird verschluckt. Tab, Enter und Esc gehören dem Dialog. Die beiden Cursor folgen
einander, und die Zeile bleibt auf einem gespiegelten Bildschirm von links nach rechts.

## Siehe auch

- [`HexLine` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
