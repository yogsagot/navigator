<!-- source: 2693d2f09389 -->
# Timer

Un widget invizibil care ridică un `TimerEvent` la fiecare `interval` milisecunde, pe care widgetul în care se află îl tratează ca `on_timer`. Nu desenează nimic și nu ocupă loc: puneți-l într-un arbore și bate cât timp este montat.

![O casetă de dialog care spune că se închide în 10 secunde, textul ei ținut la zi de un temporizator](../../en/widgets/shots/timer.svg)

## În marcaj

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

Temporizatorul schimbă o proprietate, iar textul legat de ea o urmează. Un rând `on_timer:` în marcaj este o instrucțiune rulată la fiecare bătaie; pentru a numi în schimb o metodă, dați temporizatorului un `id` și scrieți `on_<id>_timer` în jumătatea scrisă manual.

## În Python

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

Un `TimerEvent` pornește de la temporizator spre exterior, ca orice eveniment emis, așa că îl primește cel mai apropiat widget cu `on_timer`; întoarceți `True` pentru a spune că este tratat. O bătaie este livrată prin coada de evenimente, așa că handlerul rulează într-un lot, ca al unei taste, iar ce schimbă este desenat în cadrul următor.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `interval` | `1000` | Milisecundele dintre evenimente. `0` sau mai puțin îl oprește; o schimbare reia numărătoarea. |

| Eveniment | Handler | Poartă |
|---|---|---|
| `TimerEvent` | `on_timer` | Nimic. |

Numără doar cât timp este montat: de când intră într-un arbore activ, sau de când pornește aplicația, pentru un arbore montat înainte, până când este eliminat. Pus înapoi, pornește o numărătoare nouă. Ceasul său este `call_every` al aplicației; folosiți-l direct pentru o repetare care nu are nevoie de un widget.

## Vedeți și

- [`Timer` în referința bibliotecii](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), care se rotește după același ceas
- [Evenimente, comenzi și taste](../05-events-commands-keys.md), pentru cum călătorește un eveniment emis
