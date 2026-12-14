<!-- source: 2693d2f09389 -->
# Timer

Neviditeľný widget, ktorý každých `interval` milisekúnd vyvolá `TimerEvent`, aby ho to, v čom je umiestnený, obslúžilo
ako `on_timer`. Nič nekreslí a nezaberá miesto: vložte ho do stromu a tiká, kým je pripojený.

![Dialógové okno, ktoré hlási, že sa zavrie o 10 sekúnd; jeho text udržiava časovač](../../en/widgets/shots/timer.svg)

## V značkovaní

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

Časovač mení vlastnosť a text na ňu naviazaný ju nasleduje. Riadok `on_timer:` v značkovaní je príkaz spúšťaný pri
každom tiknutí; ak chcete namiesto toho uviesť metódu, dajte časovaču `id` a v ručne písanej polovici napíšte
`on_<id>_timer`.

## V Pythone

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

`TimerEvent` putuje od časovača smerom von ako každá vyslaná udalosť, takže ju dostane najbližší widget s `on_timer`;
vráťte `True`, ak chcete povedať, že je obslúžená. Tiknutie sa doručuje cez frontu udalostí, takže obsluha beží
v dávke ako pri klávese a to, čo zmení, sa vykreslí v ďalšej snímke.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `interval` | `1000` | Milisekundy medzi udalosťami. `0` alebo menej ho zastaví; zmena začne počítanie odznova. |

| Udalosť | Obsluha | Nesie |
|---|---|---|
| `TimerEvent` | `on_timer` | Nič. |

Počíta len vtedy, keď je pripojený: od chvíle, keď sa pridá k živému stromu, alebo pri strome pripojenom skôr od
spustenia aplikácie, až kým sa neodstráni. Keď ho vrátite späť, začne počítať odznova. Jeho hodinami je `call_every`
aplikácie; pre opakovanie, ktoré nepotrebuje widget, ho použite priamo.

## Pozri tiež

- [`Timer` v referenčnej príručke knižnice](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), ktorý sa otáča na tých istých hodinách
- [Udalosti, príkazy a klávesy](../05-events-commands-keys.md) o tom, ako putuje vyslaná udalosť
