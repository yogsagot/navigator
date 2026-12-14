<!-- source: 2693d2f09389 -->
# Timer

En usynlig widget, der rejser en `TimerEvent` hvert `interval` millisekunder, som det, den sidder i, kan håndtere som
`on_timer`. Den tegner ingenting og fylder ingen plads: sæt den i et træ, så tikker den, mens den er monteret.

![En dialogboks, der siger, at den lukker om 10 sekunder, dens tekst holdt ajour af en timer](../../en/widgets/shots/timer.svg)

## I markup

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

Timeren ændrer en egenskab, og teksten, der er bundet til den, følger med. En `on_timer:`-linje i markup er en
sætning, der køres ved hvert tik; for i stedet at navngive en metode skal du give timeren et `id` og skrive
`on_<id>_timer` i den håndskrevne halvdel.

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

En `TimerEvent` går udad fra timeren som enhver udsendt hændelse, så den nærmeste widget med `on_timer` får den;
returnér `True` for at sige, at den er håndteret. Et tik leveres gennem hændelseskøen, så handleren kører i en batch
som en tasts, og det, den ændrer, tegnes i den næste frame.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `interval` | `1000` | Millisekunder mellem hændelserne. `0` eller mindre stopper den; en ændring starter tællingen forfra. |

| Hændelse | Handler | Bærer |
|---|---|---|
| `TimerEvent` | `on_timer` | Ingenting. |

Den tæller kun, mens den er monteret: fra den kommer ind i et levende træ, eller fra programmet starter for et træ,
der blev monteret før, indtil den fjernes. Sættes den tilbage, starter en ny tælling. Dens ur er programmets
`call_every`; brug det direkte til en gentagelse, der ikke behøver nogen widget.

## Se også

- [`Timer` i biblioteksreferencen](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), som drejer på det samme ur
- [Hændelser, kommandoer og taster](../05-events-commands-keys.md) for, hvordan en udsendt hændelse bevæger sig
