# HexLine

The bytes of another line's text as hex pairs, edited as hex: DOS Navigator's `THexLine`, which the viewer's *Find*
box puts under *Search for*. It shows and edits the text of the [InputLine](input-line.md) its `link` names; typing in
either changes both.

![A dialog with a text line and, under it, the same text as hex bytes](shots/hex-line.svg)

## In markup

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

`data` holds the bytes. They are the text in `encoding`, but a hex edit can make bytes that are no text in it
(`FF` in UTF-8): `data` keeps them, and the text line shows `U+FFFD` for what will not decode. Read `data`, not the
text, when the bytes are what you want.

## Properties

| Property | Default | What it is |
|---|---|---|
| `link` | `None` | The `InputLine` whose text this shows; in markup, an `id` from the same document. |
| `encoding` | `"utf-8"` | What the text is in bytes. |
| `data` | `b""` | The bytes, replaced whole on every edit. |
| `cursor` | `0` | The byte the cursor is on. |
| `low` | `False` | Whether the cursor is on the byte's low nibble. |

## Keys

| Key | What it does |
|---|---|
| `0`-`9`, `A`-`F` | Set the high nibble, then the low one, then step on; past the end a `00` byte is added first |
| Left, Right | Step a nibble |
| Backspace | Delete the byte before (the one under the cursor, on its low nibble) |
| Delete | Delete the byte under the cursor |
| Up | The previous control, as Shift+Tab |

Any other printable key is swallowed. Tab, Enter and Esc are the dialog's. The two cursors follow each other, and the
line stays left to right on a mirrored screen.

## See also

- [`HexLine` in the reference](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
