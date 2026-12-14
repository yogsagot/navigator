<!-- source: ca0c83f4b971 -->
# StaticText

Ett textblock som radbryts och aldrig tar tangentbordet: Turbo Visions `TStaticText`. En dialogrutas egna ord står i
ett sådant. En rubrik som hör till en kontroll och ger den fokus är i stället en [Label](label.md).

![Statisk text i en dialogruta: ett radbrutet stycke och en centrerad rad](../../en/widgets/shots/static-text.svg)

## I märkspråket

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

`StaticText` är en rad hög om den inte säger annat: ge den en `height` för radbruten text.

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

Ändra vad den säger genom att tilldela `text`; den ritas om.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `text` | `""` | Texten. Den kan innehålla radbrytningar och en `~A~`-följd, ritad i genvägsfärgen. |
| `align` | `"left"` | `left`, `center` eller `right`, för varje rad för sig. |
| `wrap` | `False` | Bryter en rad som är längre än widgeten till nästa; avstängt klipps raden. |
| `links` | `False` | Skriver en `http://`- eller `https://`-adress i texten som en hyperlänk som terminalen kan öppna. |

## Se även

- [`StaticText` i biblioteksreferensen](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
