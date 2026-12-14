<!-- source: ca0c83f4b971 -->
# StaticText

Ein Textblock, der umbricht und nie die Tastatur nimmt: Turbo Visions `TStaticText`. Die eigenen Worte eines Dialogs
stehen in einem solchen. Eine Beschriftung, die zu einem Steuerelement gehört und es fokussiert, ist stattdessen ein
[Label](label.md).

![Statischer Text in einem Dialog: ein umbrochener Absatz und eine zentrierte Zeile](../../en/widgets/shots/static-text.svg)

## In Markup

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

`StaticText` ist eine Zeile hoch, sofern nichts anderes angegeben ist: Geben Sie umbrochenem Text eine `height`.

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

Was er sagt, ändern Sie durch Zuweisen von `text`; er wird neu gezeichnet.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `text` | `""` | Der Text. Er darf Zeilenumbrüche und einen `~A~`-Abschnitt enthalten, der in der Kurztastenfarbe gezeichnet wird. |
| `align` | `"left"` | `left`, `center` oder `right`, für jede Zeile einzeln. |
| `wrap` | `False` | Bricht eine Zeile, die länger als das Widget ist, in die nächste um; ausgeschaltet, wird die Zeile abgeschnitten. |
| `links` | `False` | Schreibt eine `http://`- oder `https://`-Adresse im Text als Hyperlink, den das Terminal öffnen kann. |

## Siehe auch

- [`StaticText` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
