<!-- source: c05477d6bb32 -->
# Button

En boks, der kan trykkes på, med en centreret tekst og en skygge af halve blokke: Turbo Visions `TButton`, som DOS
Navigator tegner den. `►` og `◄` markerer den knap, Enter ville trykke på. Når der trykkes på den, beder den om sin
`command` eller udsender et klik.

![En dialogboks med en Browse-knap ved siden af et felt, over OK og Cancel](../../en/widgets/shots/button.svg)

## I markup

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

En knap er to rækker høj (forsiden og skyggen) og én kolonne bredere end forsiden. `on_click:` er en handler på én
linje; uden en sådan linje når et klik på et barn med et `id` frem til Python-halvdelen som `on_<id>_click`:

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

En knap, der kører en kommando i stedet for at udsende et klik, får den som `command=`: en kommandoklasse eller -instans,
som der bedes om, sådan som en tast eller et menupunkt ville bede om den.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `text` | `""` | Teksten, med ét `~A~`-stykke, der markerer det bogstav, som trykker på den. |
| `default` | `False` | Om Enter trykker på denne knap fra et hvilket som helst sted i dialogboksen. Én pr. dialogboks. |
| `command` | `None` | En kommandoklasse eller -instans at bede om ved tryk; `None` udsender i stedet et klik. |
| `flat` | `False` | Tegnet uden skygge, så forsiden fylder rektanglet: en lille knap på én række ved siden af en linje. |
| `down` | `False` | Om den tegnes trykket ned: holdt under musen eller under mellemrumstasten. |

## Hændelser og taster

| Hændelse | Hvornår |
|---|---|
| `ClickEvent` (`on_click`) | Trykket med Enter, Space, dens Alt+bogstav eller et klik, og den har ingen `command` |

| Tast | Hvad den gør |
|---|---|
| Enter, Space | Tryk på den; Space klikker, når tasten slippes |
| Alt+bogstav | Tag tastaturet og tryk, fra et hvilket som helst sted i dialogboksen |
| Left, Up, Right, Down | Tastaturet til nabo-knappen i rækken |

Et klik kommer, når museknappen slippes over den. Dens tooltip nævner de taster, der trykker på den.

## Se også

- [`Button` i biblioteksreferencen](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md), [Hændelser, kommandoer og taster](../05-events-commands-keys.md)
