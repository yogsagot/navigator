<!-- source: 2693d2f09389 -->
# Timer

Her `interval` millisekuntda `TimerEvent` döredýän görünmeýän widjet, ol haýsy widjetiň içinde dursa, şonuň ony
`on_timer` hökmünde işlemegi üçin. Ol hiç zat çyzmaýar we ýer tutmaýar: ony agaja goýuň, ol goşulgy wagty
çykyldap durýar.

![Taýmeriň täzeläp durýan teksti bilen 10 sekuntdan ýapyljakdygyny aýdýan dialog penjiresi](../../en/widgets/shots/timer.svg)

## Belgilemede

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

Taýmer häsiýeti üýtgedýär, oňa baglanan tekst hem oňa eýerýär. Belgilemedäki `on_timer:` setiri her çykyldyda
işledilýän operatordyr; onuň ýerine metody atlandyrmak üçin taýmere `id` beriň we el bilen ýazylan ýarymda
`on_<id>_timer` ýazyň.

## Python-da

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

`TimerEvent` islendik iberilen waka ýaly taýmerden daşaryk gidýär, şonuň üçin ony `on_timer`-li iň ýakyn widjet
alýar; işlenendigini aýtmak üçin `True` gaýtaryň. Çykyldy wakalar nobaty arkaly gowşurylýar, şonuň üçin işleýji
düwmäniňki ýaly toplumda işleýär, onuň üýtgeden zady bolsa indiki kadrda çyzylýar.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `interval` | `1000` | Wakalaryň arasyndaky millisekuntlar. `0` ýa-da ondan az ony saklaýar; üýtgeme sanamagy täzeden başlaýar. |

| Waka | Işleýji | Näme göterýär |
|---|---|---|
| `TimerEvent` | `on_timer` | Hiç zat. |

Ol diňe goşulgy wagty sanaýar: janly agaja goşulan pursatyndan ýa-da öň goşulan agaç üçin programma başlan
pursatyndan, aýrylýança. Ony yzyna goýmak täze sanamagy başlaýar. Onuň sagady programmanyň `call_every`-sidir;
widjet gerek bolmadyk gaýtalama üçin şony gönüden-göni ulanyň.

## Şeýle hem serediň

- [`Timer` kitaphana salgylanmasynda](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), şol bir sagatda aýlanýar
- Iberilen wakanyň nähili ýol geçýändigi üçin [Wakalar, buýruklar we düwmeler](../05-events-commands-keys.md)
