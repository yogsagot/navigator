<!-- source: c05477d6bb32 -->
# Button

En ruta att trycka på, med en centrerad rubrik och en skugga av halvblock: Turbo Visions `TButton` så som DOS Navigator
ritar den. `►` och `◄` markerar knappen som Enter skulle trycka. Tryckt ber den om sitt `command`, eller skickar ett
klick.

![En dialogruta med knappen Browse bredvid ett fält, ovanför OK och Cancel](../../en/widgets/shots/button.svg)

## I märkspråket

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

En knapp är två rader hög (dess yta och dess skugga) och en kolumn bredare än sin yta. `on_click:` är en hanterare på
en rad; utan någon rad når ett klick på ett barn med ett `id` den handskrivna Python-halvan som `on_<id>_click`:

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

En knapp som kör ett kommando i stället för att skicka ett klick tar emot det som `command=`: en kommandoklass eller
en instans, som efterfrågas på samma sätt som en tangent eller ett menyval skulle göra.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `text` | `""` | Rubriken, med en `~A~`-följd som markerar bokstaven som trycker den. |
| `default` | `False` | Om Enter trycker den här knappen var som helst i dialogrutan. En per dialogruta. |
| `command` | `None` | En kommandoklass eller instans att be om när den trycks; `None` skickar i stället ett klick. |
| `flat` | `False` | Ritad utan skugga, med ytan över hela rektangeln: en liten enradsknapp bredvid en rad. |
| `down` | `False` | Om den ritas nedtryckt: hållen under musen eller under Space. |

## Händelser och tangenter

| Händelse | När |
|---|---|
| `ClickEvent` (`on_click`) | Tryckt med Enter, Space, sin Alt+bokstav eller ett klick, och den har inget `command` |

| Tangent | Vad den gör |
|---|---|
| Enter, Space | Tryck den; Space klickar när den släpps |
| Alt+bokstav | Ta tangentbordet och tryck, var som helst i dialogrutan |
| Left, Up, Right, Down | Tangentbordet till grannknappen i raden |

Ett klick kommer när musknappen släpps över den. Dess verktygstips nämner tangenterna som trycker den.

## Se även

- [`Button` i biblioteksreferensen](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md), [Händelser, kommandon och tangenter](../05-events-commands-keys.md)
