<!-- source: ca0c83f4b971 -->
# StaticText

En tekstblokk som brytes og aldri tar tastaturet: Turbo Visions `TStaticText`. En dialogboks' egne ord står i en slik.
En tekst som hører til en kontroll og gir den fokus, er en [Label](label.md) i stedet.

![Statisk tekst i en dialogboks: et ombrutt avsnitt og en sentrert linje](../../en/widgets/shots/static-text.svg)

## I markering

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

`StaticText` er én rad høy med mindre den sier noe annet: gi den en `height` for ombrutt tekst.

## I Python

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

Endre det den sier ved å tilordne `text`; den tegnes på nytt.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `text` | `""` | Teksten. Den kan inneholde linjeskift og én `~A~`-sekvens, tegnet i hurtigtastfargen. |
| `align` | `"left"` | `left`, `center` eller `right`, for hver linje for seg. |
| `wrap` | `False` | Bryter en linje som er lengre enn widgeten, over på neste; av, kuttes linjen. |
| `links` | `False` | Skriver en `http://`- eller `https://`-adresse i teksten som en hyperkobling terminalen kan åpne. |

## Se også

- [`StaticText` i bibliotekreferansen](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
