<!-- source: c05477d6bb32 -->
# Button

En boks som kan trykkes, med sentrert tekst og en skygge av halvblokker: Turbo Visions `TButton` slik DOS Navigator tegner den. `►` og `◄` markerer knappen Enter ville trykke. Når den trykkes, ber den om sin `command`, eller sender et klikk.

![En dialogboks med en Browse-knapp ved siden av et felt, over OK og Cancel](../../en/widgets/shots/button.svg)

## I markering

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

En knapp er to rader høy (forsiden og skyggen) og én kolonne bredere enn forsiden. `on_click:` er en behandler på én linje; uten en slik linje når et klikk på et barn med en `id` Python-halvdelen som `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## I Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

En knapp som kjører en kommando i stedet for å sende et klikk, tar den som `command=`: en kommandoklasse eller -instans, bedt om slik en tast eller et menyvalg ville be om den.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `text` | `""` | Teksten, med én `~A~`-sekvens som markerer bokstaven som trykker den. |
| `default` | `False` | Om Enter trykker denne knappen fra hvor som helst i dialogboksen. Én per dialogboks. |
| `command` | `None` | En kommandoklasse eller -instans å be om når den trykkes; `None` sender et klikk i stedet. |
| `flat` | `False` | Tegnet uten skygge, med forsiden over hele rektangelet: en liten knapp på én rad ved siden av en linje. |
| `down` | `False` | Om den tegnes nedtrykket: holdt under musen eller under mellomromstasten. |

## Hendelser og taster

| Hendelse | Når |
|---|---|
| `ClickEvent` (`on_click`) | Trykket med Enter, Space, sin Alt+bokstav eller et klikk, og den har ingen `command` |

| Tast | Hva den gjør |
|---|---|
| Enter, Space | Trykker den; Space klikker når tasten slippes |
| Alt+bokstav | Tar tastaturet og trykker, fra hvor som helst i dialogboksen |
| Left, Up, Right, Down | Tastaturet til naboknappen i raden |

Et klikk kommer når museknappen slippes over den. Verktøytipset dens nevner tastene som trykker den.

## Se også

- [`Button` i bibliotekreferansen](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md), [Hendelser, kommandoer og taster](../05-events-commands-keys.md)
