<!-- source: 2693d2f09389 -->
# Timer

Ósýnilegur viðmótshluti sem sendir `TimerEvent` á `interval` millisekúndna fresti, svo að það sem hann situr í geti
meðhöndlað hann sem `on_timer`. Hann teiknar ekkert og tekur ekkert pláss: settu hann í tré og hann tifar meðan hann
er tengdur (mounted).

![Svargluggi sem segist lokast eftir 10 sekúndur, textanum haldið við af tímastilli](../../en/widgets/shots/timer.svg)

## Í ívafi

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

Tímastillirinn breytir eiginleika, og textinn sem er bundinn við hann fylgir. Lína `on_timer:` í ívafi er setning sem
keyrð er við hvert tif; til að nefna aðferð í staðinn skaltu gefa tímastillinum `id` og skrifa `on_<id>_timer` í
handskrifaða helminginn.

## Í Python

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

`TimerEvent` fer út á við frá tímastillinum eins og hver annar sendur atburður, svo að næsti viðmótshluti með
`on_timer` fær hann; skilaðu `True` til að segja að hann sé meðhöndlaður. Tif er afhent í gegnum atburðabiðröðina,
svo að meðhöndlarinn keyrir í runu eins og lykill, og það sem hann breytir er teiknað í næsta ramma.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `interval` | `1000` | Millisekúndur milli atburða. `0` eða minna stöðvar hann; breyting byrjar talninguna upp á nýtt. |

| Atburður | Meðhöndlari | Ber með sér |
|---|---|---|
| `TimerEvent` | `on_timer` | Ekkert. |

Hann telur aðeins meðan hann er tengdur: frá því að hann bætist í lifandi tré, eða frá því að forritið ræsist fyrir
tré sem var tengt áður, þar til hann er fjarlægður. Að setja hann aftur inn byrjar nýja talningu. Klukkan hans er
`call_every` forritsins; notaðu hana beint fyrir endurtekningu sem þarf engan viðmótshluta.

## Sjá einnig

- [`Timer` í uppflettiriti forritasafns](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), sem snýst á sömu klukku
- [Atburðir, skipanir og lyklar](../05-events-commands-keys.md) um það hvernig sendur atburður ferðast
