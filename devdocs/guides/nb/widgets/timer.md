<!-- source: 2693d2f09389 -->
# Timer

En usynlig widget som sender en `TimerEvent` hvert `interval` millisekund, som det den sitter i kan behandle som `on_timer`. Den tegner ingenting og tar ingen plass: sett den inn i et tre, så tikker den mens den er montert.

![En dialogboks som sier at den lukkes om 10 sekunder, med teksten holdt oppdatert av en timer](../../en/widgets/shots/timer.svg)

## I markering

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

Timeren endrer en egenskap, og teksten som er bundet til den, følger etter. En `on_timer:`-linje i markering er en setning som kjøres ved hvert tikk; for å angi en metode i stedet gir du timeren en `id` og skriver `on_<id>_timer` i den håndskrevne halvdelen.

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

En `TimerEvent` går utover fra timeren som enhver utsendt hendelse, så den nærmeste widgeten med `on_timer` får den; returner `True` for å si at den er behandlet. Et tikk leveres gjennom hendelseskøen, så behandleren kjører i en bunt som en tasts, og det den endrer, tegnes i neste bilde.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `interval` | `1000` | Millisekunder mellom hendelsene. `0` eller mindre stopper den; en endring starter tellingen på nytt. |

| Hendelse | Behandler | Bærer |
|---|---|---|
| `TimerEvent` | `on_timer` | Ingenting. |

Den teller bare mens den er montert: fra den blir med i et levende tre, eller fra programmet starter for et tre montert før det, til den fjernes. Settes den inn igjen, starter en ny telling. Klokken dens er programmets `call_every`; bruk den direkte for en gjentakelse som ikke trenger noen widget.

## Se også

- [`Timer` i bibliotekreferansen](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), som går på samme klokke
- [Hendelser, kommandoer og taster](../05-events-commands-keys.md) for hvordan en utsendt hendelse reiser
