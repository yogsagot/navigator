# StaticText

A block of text that wraps and never takes the keyboard: Turbo Vision's `TStaticText`. A dialog's own words go in
one. A caption that belongs to a control and focuses it is a [Label](label.md) instead.

![Static text in a dialog: a wrapped paragraph and a centred line](shots/static-text.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` is one row high unless it says otherwise: give it a `height` for wrapped text.

## In Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Change what it says by assigning `text`; it repaints.

## Properties

| Property | Default | What it is |
|---|---|---|
| `text` | `""` | The text. It may carry newlines and one `~A~` run, painted in the shortcut colour. |
| `align` | `"left"` | `left`, `center` or `right`, for each line separately. |
| `wrap` | `False` | Breaks a line longer than the widget onto the next one; off, the line is clipped. |
| `links` | `False` | Writes an `http://` or `https://` address in the text as a hyperlink the terminal can open. |

## See also

- [`StaticText` in the reference](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
