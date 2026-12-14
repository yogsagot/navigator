<!-- source: a743ccc0260b -->
# Modal

En fast, centreret boks med ramme, der holder på alt input, indtil den lukker: den ramme, titel og lukkeikon, som
enhver [Dialog](dialog.md) har, uden knapperne og svaret. Brug den til en boks, der viser noget og tages ned af kode,
som et "vent venligst"; brug en `Dialog` til alt, der spørger.

![En modal boks, der siger, at den læser en mappe](../../en/widgets/shots/modal.svg)

## I markup

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Størrelsen er bundet til `modal_width` og `modal_height`, og boksen er centreret: sæt dem, aldrig `width` og
`height`, ellers strækkes boksen over hele skærmen, når den vises.

## I Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

En modal har ingen `execute()`: sæt den op med programmets `overlay()` og tag den ned med `close()`. Taster og klik
uden for den når intet, mens den er oppe, og fokus vender tilbage dertil, hvor det var, når den lukker.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `title` | `""` | Centreret på den øverste kant, med et mellemrum på hver side. |
| `modal_width`, `modal_height` | `50`, `10` | Den størrelse, den beder om; den er centreret. |
| `closable` | `True` | Om hjørnet `[■]` tegnes, og et klik på det lukker boksen. |
| `first_focus` | `None` | Det kontrolelement, tastaturet går til først, ellers det første i tab-rækkefølgen. |
| `help_topic` | `""` | Hvad F1 viser, mens tastaturet er herinde. |

Stilegenskaber: `border` (som standard `double`) og delene `::title` og `::icon`. En modal kaster en skygge.

## Taster

| Tast | Hvad den gør |
|---|---|
| Alt+bogstav | Aktiverer det kontrolelement, hvis tekst markerer det bogstav med `~` |

Tab og Esc tilhører en [Dialog](dialog.md); en bar modal overlader dem til sine kontrolelementer.

## Se også

- [`Modal` i biblioteksreferencen](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
