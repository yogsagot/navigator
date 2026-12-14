<!-- source: 2693d2f09389 -->
# Timer

Nevidljivi widget koji svakih `interval` milisekundi podiže `TimerEvent`, da ga ono u čemu se nalazi obradi kao
`on_timer`. Ne iscrtava ništa i ne zauzima mjesto: stavite ga u stablo i otkucava dok je montiran.

![Dijaloški okvir koji javlja da se zatvara za 10 sekundi, a tekst mu osvježava timer](../../en/widgets/shots/timer.svg)

## U označavanju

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

Timer mijenja svojstvo, a tekst vezan za njega slijedi ga. Redak `on_timer:` u označavanju je naredba koja se izvodi
pri svakom otkucaju; da biste umjesto toga imenovali metodu, dajte timeru `id` i napišite `on_<id>_timer` u ručno
pisanoj polovici.

## U Pythonu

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

`TimerEvent` putuje od timera prema van kao svaki odaslani događaj, pa ga dobiva najbliži widget s `on_timer`;
vratite `True` da biste rekli da je obrađen. Otkucaj se isporučuje kroz red događaja, pa se rukovatelj izvodi u
skupini kao i rukovatelj tipke, a ono što promijeni iscrtava se u sljedećem okviru.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `interval` | `1000` | Milisekunde između događaja. `0` ili manje ga zaustavlja; promjena počinje brojanje iznova. |

| Događaj | Rukovatelj | Nosi |
|---|---|---|
| `TimerEvent` | `on_timer` | Ništa. |

Broji samo dok je montiran: od trenutka kad se pridruži živom stablu, ili od pokretanja aplikacije za stablo
montirano prije toga, sve dok se ne ukloni. Ponovno postavljanje počinje novo brojanje. Njegov sat je aplikacijin
`call_every`; za ponavljanje kojem ne treba widget koristite njega izravno.

## Vidi također

- [`Timer` u referentnom priručniku knjižnice](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), koji se okreće na istom satu
- [Događaji, naredbe i tipke](../05-events-commands-keys.md) o tome kako putuje odaslani događaj
