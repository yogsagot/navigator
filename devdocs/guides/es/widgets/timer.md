<!-- source: 2693d2f09389 -->
# Timer

Un widget invisible que lanza un `TimerEvent` cada `interval` milisegundos, para que lo maneje como `on_timer` aquello en lo que está. No pinta nada ni ocupa espacio: se pone en un árbol y hace tictac mientras está montado.

![Un cuadro de diálogo que dice que se cierra en 10 segundos, con su texto actualizado por un temporizador](../../en/widgets/shots/timer.svg)

## En el marcado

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

El temporizador cambia una propiedad, y el texto enlazado a ella la sigue. Una línea `on_timer:` en el marcado es una sentencia que se ejecuta en cada tic; para nombrar un método en su lugar, se le da un `id` al temporizador y se escribe `on_<id>_timer` en la mitad escrita a mano.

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

Un `TimerEvent` sale hacia fuera desde el temporizador como cualquier evento emitido, así que lo recibe el widget más cercano con `on_timer`; devuelva `True` para indicar que está manejado. El tic se entrega a través de la cola de eventos, así que el manejador se ejecuta en un lote como el de una tecla, y lo que cambie se pinta en el siguiente fotograma.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `interval` | `1000` | Milisegundos entre eventos. `0` o menos lo detiene; un cambio reinicia la cuenta. |

| Evento | Manejador | Lleva |
|---|---|---|
| `TimerEvent` | `on_timer` | Nada. |

Solo cuenta mientras está montado: desde que se une a un árbol vivo, o desde que arranca la aplicación si el árbol se montó antes, hasta que se quita. Volver a ponerlo inicia una cuenta nueva. Su reloj es el `call_every` de la aplicación; úselo directamente para una repetición que no necesita ningún widget.

## Véase también

- [`Timer` en la referencia de la biblioteca](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), que gira con el mismo reloj
- [Eventos, comandos y teclas](../05-events-commands-keys.md), sobre cómo viaja un evento emitido
