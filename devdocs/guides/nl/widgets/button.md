<!-- source: c05477d6bb32 -->
# Button

Een indrukbaar vak met een gecentreerd opschrift en een schaduw van halve blokken: Turbo Vision's `TButton` zoals
DOS Navigator die tekent. `►` en `◄` markeren de knop die Enter zou indrukken. Ingedrukt vraagt hij om zijn `command`,
of zendt hij een klik uit.

![Een dialoogvenster met een knop Browse naast een veld, boven OK en Cancel](../../en/widgets/shots/button.svg)

## In opmaak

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

Een knop is twee rijen hoog (zijn vlak en zijn schaduw) en één kolom breder dan zijn vlak. `on_click:` is een
handler van één regel; zonder zo'n regel bereikt een klik op een kind met een `id` de Python-helft als
`on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## In Python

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

Een knop die een opdracht uitvoert in plaats van een klik uit te zenden, krijgt die als `command=`: een
opdrachtklasse of -instantie, waarom gevraagd wordt zoals een toets of een menu-item erom zou vragen.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `text` | `""` | Het opschrift, met één `~A~`-reeks die de letter markeert die de knop indrukt. |
| `default` | `False` | Of Enter deze knop indrukt vanaf elke plek in het dialoogvenster. Eén per dialoogvenster. |
| `command` | `None` | Een opdrachtklasse of -instantie om bij indrukken om te vragen; `None` zendt in plaats daarvan een klik uit. |
| `flat` | `False` | Getekend zonder schaduw, het vlak vult de rechthoek: een kleine knop van één rij naast een regel. |
| `down` | `False` | Of hij ingedrukt getekend wordt: vastgehouden onder de muis of onder Space. |

## Events en toetsen

| Event | Wanneer |
|---|---|
| `ClickEvent` (`on_click`) | Ingedrukt door Enter, Space, zijn Alt+letter of een klik, en hij heeft geen `command` |

| Toets | Wat het doet |
|---|---|
| Enter, Space | Indrukken; Space klikt wanneer hij wordt losgelaten |
| Alt+letter | Het toetsenbord nemen en indrukken, vanaf elke plek in het dialoogvenster |
| Left, Up, Right, Down | Het toetsenbord naar de naburige knop van de rij |

Een klik komt wanneer de muisknop erboven wordt losgelaten. Zijn tooltip noemt de toetsen die hem indrukken.

## Zie ook

- [`Button` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md), [Events, opdrachten en toetsen](../05-events-commands-keys.md)
