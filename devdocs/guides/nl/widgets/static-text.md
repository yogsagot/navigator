<!-- source: ca0c83f4b971 -->
# StaticText

Een tekstblok dat afbreekt en nooit het toetsenbord neemt: `TStaticText` van Turbo Vision. De eigen woorden van een dialoogvenster komen erin. Een opschrift dat bij een besturingselement hoort en het de focus geeft is in plaats daarvan een [Label](label.md).

![Statische tekst in een dialoogvenster: een afgebroken alinea en een gecentreerde regel](../../en/widgets/shots/static-text.svg)

## In opmaak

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

`StaticText` is één rij hoog tenzij het anders zegt: geef het een `height` voor afgebroken tekst.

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

Verander wat het zegt door `text` toe te wijzen; het wordt opnieuw getekend.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `text` | `""` | De tekst. Die mag regeleinden bevatten en één `~A~`-reeks, getekend in de sneltoetskleur. |
| `align` | `"left"` | `left`, `center` of `right`, voor elke regel apart. |
| `wrap` | `False` | Breekt een regel die langer is dan de widget af naar de volgende; uit, dan wordt de regel afgekapt. |
| `links` | `False` | Schrijft een `http://`- of `https://`-adres in de tekst als hyperlink die de terminal kan openen. |

## Zie ook

- [`StaticText` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
