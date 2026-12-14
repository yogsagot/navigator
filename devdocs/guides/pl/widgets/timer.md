<!-- source: 2693d2f09389 -->
# Timer

Niewidoczny widżet, który co `interval` milisekund zgłasza `TimerEvent`, aby to, w czym się znajduje, obsłużyło je
jako `on_timer`. Niczego nie rysuje i nie zajmuje miejsca: umieszczony w drzewie tyka, dopóki jest zamontowany.

![Okno dialogowe z informacją, że zamknie się za 10 sekund; tekst aktualizuje czasomierz](../../en/widgets/shots/timer.svg)

## W znacznikach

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

Czasomierz zmienia właściwość, a powiązany z nią tekst za nią podąża. Wiersz `on_timer:` w znacznikach to instrukcja
wykonywana przy każdym tyknięciu; aby zamiast tego wskazać metodę, należy nadać czasomierzowi `id` i napisać
`on_<id>_timer` w ręcznie pisanej połowie.

## W Pythonie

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

`TimerEvent` wędruje od czasomierza na zewnątrz jak każde emitowane zdarzenie, więc dostaje je najbliższy widżet
z `on_timer`; zwrócenie `True` oznacza, że zostało obsłużone. Tyknięcie jest dostarczane przez kolejkę zdarzeń, więc
procedura obsługi działa w partii jak obsługa klawisza, a to, co zmieni, zostanie narysowane w następnej klatce.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `interval` | `1000` | Milisekundy między zdarzeniami. `0` lub mniej go zatrzymuje; zmiana zaczyna odliczanie od nowa. |

| Zdarzenie | Procedura obsługi | Niesie |
|---|---|---|
| `TimerEvent` | `on_timer` | Nic. |

Liczy tylko wtedy, gdy jest zamontowany: od chwili dołączenia do żywego drzewa albo, dla drzewa zamontowanego
wcześniej, od startu aplikacji, aż do usunięcia. Ponowne umieszczenie zaczyna liczenie od nowa. Jego zegarem jest
`call_every` aplikacji; do powtarzania, które nie potrzebuje widżetu, należy używać go bezpośrednio.

## Zobacz też

- [`Timer` w dokumentacji biblioteki](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), który obraca się na tym samym zegarze
- [Zdarzenia, polecenia i klawisze](../05-events-commands-keys.md) o tym, jak wędruje emitowane zdarzenie
