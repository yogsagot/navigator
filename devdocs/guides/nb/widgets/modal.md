<!-- source: a743ccc0260b -->
# Modal

En fast, sentrert boks med ramme som holder på all inndata til den lukkes: rammen, tittelen og lukkeikonet hver [Dialog](dialog.md) har, uten knappene og svaret. Bruk den for en boks som viser noe og tas ned av kode, som en «vennligst vent»; bruk en `Dialog` for alt som spør.

![En modal boks som sier at den leser en katalog](../../en/widgets/shots/modal.svg)

## I markering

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

Størrelsen er bundet til `modal_width` og `modal_height`, og boksen er sentrert: sett dem, aldri `width` og `height`, ellers strekkes boksen over hele skjermen når den vises.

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

En modal har ingen `execute()`: sett den opp med programmets `overlay()` og ta den ned med `close()`. Taster og klikk utenfor den når ingenting mens den er oppe, og fokuset går tilbake dit det var når den lukkes.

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

| Egenskap | Standard | Hva den er |
|---|---|---|
| `title` | `""` | Sentrert på øvre kant, med et mellomrom på hver side. |
| `modal_width`, `modal_height` | `50`, `10` | Størrelsen den ber om; den er sentrert. |
| `closable` | `True` | Om `[■]`-hjørnet tegnes og et klikk på det lukker boksen. |
| `first_focus` | `None` | Kontrollen tastaturet går til først, eller den første i tabulatorrekkefølgen. |
| `help_topic` | `""` | Det F1 viser mens tastaturet er her inne. |

Stilegenskaper: `border` (`double` som standard) og delene `::title` og `::icon`. En modal kaster skygge.

## Taster

| Tast | Hva den gjør |
|---|---|
| Alt+bokstav | Aktiverer kontrollen hvis tekst markerer den bokstaven med `~` |

Tab og Esc tilhører en [Dialog](dialog.md); en ren modal overlater dem til kontrollene sine.

## Se også

- [`Modal` i bibliotekreferansen](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
