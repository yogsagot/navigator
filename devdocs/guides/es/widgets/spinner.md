<!-- source: b45439e2b546 -->
# Spinner

Una celda que gira mientras se trabaja: para un trabajo cuyo final no se puede prever, de modo que un cuadro que dice
*Reading file* no parezca un programa colgado. Avanza por sí sola, cada `interval` milisegundos, mientras está en la
pantalla.

![Un cuadro leyendo un archivo, con un indicador girando junto a su mensaje](../../en/widgets/shots/spinner.svg)

## En el marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## En Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Empieza a girar cuando se monta y se detiene cuando se retira: no hay nada que iniciar ni detener a mano. Se pone
`interval` a `0` para dejarlo quieto, o se oculta (`visible`) una vez terminado el trabajo.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `interval` | `100` | Milisegundos entre fotogramas; `0` o menos lo deja quieto. |
| `frame` | `0` | Qué fotograma se muestra; cuenta hacia arriba sin fin, y la celda lo muestra módulo la longitud del juego. |

| Propiedad de estilo | Predeterminado | Qué es |
|---|---|---|
| `frames` | `auto` | Los caracteres por los que gira: `auto` y `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) o `ascii`. |

Sus propios valores se asignan después de la construcción (`spinner.interval = 0`), no se pasan como argumentos con
nombre.

## Véase también

- [`Spinner` en la referencia de la biblioteca](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) para un trabajo cuya duración se conoce
- [Timer](timer.md), que funciona con el mismo reloj
