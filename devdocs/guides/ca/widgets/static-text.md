<!-- source: ca0c83f4b971 -->
# StaticText

Un bloc de text que es parteix en línies i mai no pren el teclat: el `TStaticText` de Turbo Vision. Les paraules
pròpies d'un quadre de diàleg hi van a dins. Un rètol que pertany a un control i hi dona el focus és, en canvi, una
[Label](label.md).

![Text estàtic en un quadre de diàleg: un paràgraf partit en línies i una línia centrada](../../en/widgets/shots/static-text.svg)

## En marcatge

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

`StaticText` fa una fila d'alçada tret que digui el contrari: doneu-li una `height` per al text partit en línies.

## En Python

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

Canvieu el que diu assignant `text`; es repinta.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `text` | `""` | El text. Pot portar salts de línia i un tram `~A~`, pintat amb el color de drecera. |
| `align` | `"left"` | `left`, `center` o `right`, per a cada línia per separat. |
| `wrap` | `False` | Passa a la línia següent una línia més llarga que el giny; desactivat, la línia es retalla. |
| `links` | `False` | Escriu una adreça `http://` o `https://` del text com un hiperenllaç que el terminal pot obrir. |

## Vegeu també

- [`StaticText` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
