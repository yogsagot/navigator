<!-- source: ca0c83f4b971 -->
# StaticText

En tekstblok, der ombrydes og aldrig tager tastaturet: Turbo Visions `TStaticText`. En dialogboks' egne ord står i en
sådan. En tekst, der hører til et kontrolelement og giver det fokus, er i stedet en [Label](label.md).

![Statisk tekst i en dialogboks: et ombrudt afsnit og en centreret linje](../../en/widgets/shots/static-text.svg)

## I markup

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

`StaticText` er én række høj, medmindre den siger andet: giv den en `height` til ombrudt tekst.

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

Ændr, hvad den siger, ved at tildele `text`; den gentegnes.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `text` | `""` | Teksten. Den kan indeholde linjeskift og ét `~A~`-stykke, tegnet i genvejsfarven. |
| `align` | `"left"` | `left`, `center` eller `right`, for hver linje for sig. |
| `wrap` | `False` | Bryder en linje, der er længere end widgetten, over på den næste; slået fra beskæres linjen. |
| `links` | `False` | Skriver en `http://`- eller `https://`-adresse i teksten som et hyperlink, terminalen kan åbne. |

## Se også

- [`StaticText` i biblioteksreferencen](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
