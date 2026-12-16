<!-- source: 2693d2f09389 -->
# Timer

Un widget invisible que lanza un `TimerEvent` cada `interval` milisegundos, para que o xestione como `on_timer` aquilo
no que estea. Non pinta nada nin ocupa espazo: póñao nunha árbore e fai tic-tac mentres está montado.

![Unha caixa de diálogo que di que se pecha en 10 segundos, co texto actualizado por un temporizador](../../en/widgets/shots/timer.svg)

## En marcado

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

O temporizador cambia unha propiedade, e o texto vinculado a ela segue o cambio. Unha liña `on_timer:` no marcado é
unha instrución que se executa en cada tic; para nomear un método no seu lugar, déalle un `id` ao temporizador e
escriba `on_<id>_timer` na metade escrita a man.

## En Python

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

Un `TimerEvent` vai cara a fóra desde o temporizador coma calquera evento emitido, así que o recibe o widget máis
próximo con `on_timer`; devolva `True` para indicar que está xestionado. Cada tic entrégase a través da cola de
eventos, así que o manexador execútase nun lote coma o dunha tecla, e o que cambia píntase no seguinte fotograma.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `interval` | `1000` | Milisegundos entre eventos. `0` ou menos deteno; un cambio comeza a conta de novo. |

| Evento | Manexador | Que leva |
|---|---|---|
| `TimerEvent` | `on_timer` | Nada. |

Só conta mentres está montado: desde que se une a unha árbore viva, ou desde que arrinca a aplicación para unha árbore
montada antes, ata que se retira. Volver poñelo comeza unha conta nova. O seu reloxo é o `call_every` da aplicación;
use iso directamente para unha repetición que non precise ningún widget.

## Vexa tamén

- [`Timer` na referencia da biblioteca](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), que xira co mesmo reloxo
- [Eventos, ordes e teclas](../05-events-commands-keys.md) para como viaxa un evento emitido
