<!-- source: a743ccc0260b -->
# Modal

En fast, centrerad ruta med ram som håller all inmatning tills den stängs: ramen, titeln och stängningsikonen som varje
[Dialog](dialog.md) har, utan knapparna och svaret. Använd den för en ruta som visar något och tas bort av kod, som ett
”vänta”; använd en `Dialog` för allt som frågar.

![En modal ruta som säger att den läser en katalog](../../en/widgets/shots/modal.svg)

## I märkspråket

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

Storleken är bunden till `modal_width` och `modal_height`, och rutan centreras: sätt dem, aldrig `width` och `height`,
annars sträcks rutan över hela skärmen när den visas.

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

En modal ruta har ingen `execute()`: visa den med programmets `overlay()` och ta bort den med `close()`. Tangenter och
klick utanför den når ingenting medan den visas, och fokus går tillbaka dit det var när den stängs.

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

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `title` | `""` | Centrerad på överkanten, med ett mellanslag på var sida. |
| `modal_width`, `modal_height` | `50`, `10` | Storleken den ber om; den centreras. |
| `closable` | `True` | Om hörnet `[■]` ritas och ett klick på det stänger rutan. |
| `first_focus` | `None` | Kontrollen som tangentbordet går till först, eller den första i tabbordningen. |
| `help_topic` | `""` | Det som F1 visar medan tangentbordet är här. |

Stilegenskaper: `border` (`double` som standard) och delarna `::title` och `::icon`. En modal ruta kastar en skugga.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Alt+bokstav | Aktiverar kontrollen vars rubrik markerar den bokstaven med `~` |

Tab och Esc hör till en [Dialog](dialog.md); en ren modal ruta lämnar dem åt sina kontroller.

## Se även

- [`Modal` i biblioteksreferensen](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
