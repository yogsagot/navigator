<!-- source: 2693d2f09389 -->
# Timer

En osynlig widget som skickar en `TimerEvent` var `interval`:e millisekund, för det den sitter i att hantera som
`on_timer`. Den ritar ingenting och tar ingen plats: sätt den i ett träd så tickar den medan den är monterad.

![En dialogruta som säger att den stängs om 10 sekunder, med texten uppdaterad av en timer](../../en/widgets/shots/timer.svg)

## I märkspråket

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

Timern ändrar en egenskap, och texten som är bunden till den följer med. En `on_timer:`-rad i märkspråket är en sats som
körs vid varje tick; vill du ange en metod i stället, ge timern ett `id` och skriv `on_<id>_timer` i den handskrivna
halvan.

## I Python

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

En `TimerEvent` går utåt från timern som varje skickad händelse, så den närmaste widgeten med `on_timer` får den;
returnera `True` för att säga att den är hanterad. Ett tick levereras genom händelsekön, så hanteraren körs i en omgång
precis som en tangents, och det den ändrar ritas i nästa bildruta.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `interval` | `1000` | Millisekunder mellan händelserna. `0` eller mindre stoppar den; en ändring börjar räkningen om. |

| Händelse | Hanterare | Bär med sig |
|---|---|---|
| `TimerEvent` | `on_timer` | Ingenting. |

Den räknar bara medan den är monterad: från när den går med i ett levande träd, eller från när programmet startar för
ett träd som monterades före, tills den tas bort. Att sätta tillbaka den startar en ny räkning. Dess klocka är
programmets `call_every`; använd den direkt för en upprepning som inte behöver någon widget.

## Se även

- [`Timer` i biblioteksreferensen](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), som snurrar på samma klocka
- [Händelser, kommandon och tangenter](../05-events-commands-keys.md) om hur en skickad händelse färdas
