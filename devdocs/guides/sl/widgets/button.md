<!-- source: c05477d6bb32 -->
# Button

Pritisljivo polje z napisom na sredini in senco iz polovičnih blokov: `TButton` iz Turbo Visiona, kot ga riše DOS
Navigator. `►` in `◄` označujeta gumb, ki bi ga pritisnila tipka Enter. Ko je pritisnjen, zahteva svoj `command` ali
odda klik.

![Pogovorno okno z gumbom Browse ob polju, nad gumboma OK in Cancel](../../en/widgets/shots/button.svg)

## V oznakah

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

Gumb je visok dve vrstici (njegovo lice in njegova senca) in en stolpec širši od svojega lica. `on_click:` je
enovrstični obravnavalnik; brez te vrstice klik na otroka z `id` doseže pythonsko polovico kot `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## V Pythonu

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

Gumb, ki namesto oddaje klika zažene ukaz, ga prejme kot `command=`: razred ali primerek ukaza, ki se zahteva tako,
kot bi ga zahtevala tipka ali menijski ukaz.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `text` | `""` | Napis z enim odsekom `~A~`, ki označuje črko, s katero se gumb pritisne. |
| `default` | `False` | Ali tipka Enter pritisne ta gumb s katerega koli mesta v pogovornem oknu. En na pogovorno okno. |
| `command` | `None` | Razred ali primerek ukaza, ki se zahteva ob pritisku; `None` namesto tega odda klik. |
| `flat` | `False` | Narisan brez sence, lice zapolni pravokotnik: majhen enovrstični gumb ob vrstici. |
| `down` | `False` | Ali je narisan pritisnjen: držan pod miško ali pod preslednico. |

## Dogodki in tipke

| Dogodek | Kdaj |
|---|---|
| `ClickEvent` (`on_click`) | Pritisnjen s tipko Enter, preslednico, svojo kombinacijo Alt+črka ali klikom, in nima `command` |

| Tipka | Kaj naredi |
|---|---|
| Enter, Space | Pritisne gumb; preslednica klikne, ko jo spustite |
| Alt+črka | Prevzame tipkovnico in pritisne, s katerega koli mesta v pogovornem oknu |
| Left, Up, Right, Down | Tipkovnica na sosednji gumb v vrsti |

Klik pride, ko se gumb miške sprosti nad gumbom. Njegov namig (tooltip) navede tipke, ki ga pritisnejo.

## Glejte tudi

- [`Button` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md), [Dogodki, ukazi in tipke](../05-events-commands-keys.md)
