<!-- source: 2693d2f09389 -->
# Timer

Een onzichtbare widget die elke `interval` milliseconden een `TimerEvent` opwerpt, voor wat hem ook bevat om als
`on_timer` af te handelen. Hij tekent niets en neemt geen ruimte in: zet hem in een boom en hij tikt zolang hij
gekoppeld is.

![Een dialoogvenster dat zegt dat het over 10 seconden sluit, de tekst bijgehouden door een timer](../../en/widgets/shots/timer.svg)

## In opmaak

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

De timer verandert een eigenschap, en de tekst die eraan gebonden is volgt. Een regel `on_timer:` in opmaak is een
statement dat bij elke tik wordt uitgevoerd; om in plaats daarvan een methode te noemen, geeft u de timer een `id`
en schrijft u `on_<id>_timer` in de handgeschreven helft.

## In Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

Een `TimerEvent` gaat vanaf de timer naar buiten zoals elk uitgezonden event, dus de dichtstbijzijnde widget met
`on_timer` krijgt het; geef `True` terug om te zeggen dat het afgehandeld is. Een tik wordt via de eventwachtrij
afgeleverd, dus de handler draait in een batch zoals die van een toets, en wat hij verandert wordt in het volgende
frame getekend.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `interval` | `1000` | Milliseconden tussen events. `0` of minder stopt hem; een wijziging begint de telling opnieuw. |

| Event | Handler | Draagt |
|---|---|---|
| `TimerEvent` | `on_timer` | Niets. |

Hij telt alleen zolang hij gekoppeld is: vanaf het moment dat hij in een levende boom komt, of vanaf de start van de
applicatie voor een boom die al eerder gekoppeld was, tot hij verwijderd wordt. Hem terugzetten begint een nieuwe
telling. Zijn klok is `call_every` van de applicatie; gebruik die rechtstreeks voor een herhaling die geen widget
nodig heeft.

## Zie ook

- [`Timer` in de bibliotheekreferentie](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), die op dezelfde klok draait
- [Events, opdrachten en toetsen](../05-events-commands-keys.md) voor hoe een uitgezonden event reist
