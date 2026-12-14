<!-- source: c05477d6bb32 -->
# Button

Stlačiteľný rámček s vycentrovaným popisom a polblokovým tieňom: `TButton` z Turbo Vision, ako ho kreslí DOS Navigator.
`►` a `◄` označujú tlačidlo, ktoré by stlačil Enter. Po stlačení si vyžiada svoj `command` alebo vyšle kliknutie.

![Dialógové okno s tlačidlom Browse vedľa poľa, nad tlačidlami OK a Cancel](../../en/widgets/shots/button.svg)

## V značkovaní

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

Tlačidlo je vysoké dva riadky (jeho plocha a jeho tieň) a o jeden stĺpec širšie než jeho plocha. `on_click:` je
jednoriadková obsluha; bez tohto riadku sa kliknutie na potomka s `id` dostane do pythonovej polovice ako
`on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## V Pythone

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

Tlačidlo, ktoré namiesto vyslania kliknutia spúšťa príkaz, ho dostane ako `command=`: triedu alebo inštanciu
príkazu, vyžiadanú tak, ako by si ju vyžiadal kláves alebo položka ponuky.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `text` | `""` | Popis s jedným úsekom `~A~`, ktorý označuje písmeno, čo tlačidlo stlačí. |
| `default` | `False` | Či toto tlačidlo stlačí Enter odkiaľkoľvek v dialógovom okne. Jedno na dialógové okno. |
| `command` | `None` | Trieda alebo inštancia príkazu, ktorý sa po stlačení vyžiada; `None` namiesto toho vyšle kliknutie. |
| `flat` | `False` | Kreslí sa bez tieňa, plocha vypĺňa obdĺžnik: malé jednoriadkové tlačidlo vedľa riadku. |
| `down` | `False` | Či sa kreslí stlačené: držané pod myšou alebo pod medzerníkom. |

## Udalosti a klávesy

| Udalosť | Kedy |
|---|---|
| `ClickEvent` (`on_click`) | Stlačené klávesom Enter, medzerníkom, svojím Alt+písmeno alebo kliknutím a nemá `command` |

| Kláves | Čo robí |
|---|---|
| Enter, Space | Stlačí ho; Space klikne, keď sa uvoľní |
| Alt+písmeno | Prevezme klávesnicu a stlačí, odkiaľkoľvek v dialógovom okne |
| Left, Up, Right, Down | Klávesnica na susedné tlačidlo v rade |

Kliknutie príde, keď sa tlačidlo myši uvoľní nad ním. Jeho bublinová nápoveda menuje klávesy, ktoré ho stlačia.

## Pozri tiež

- [`Button` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md), [Udalosti, príkazy a klávesy](../05-events-commands-keys.md)
