<!-- source: 78e589ee2582 -->
# ProgressBar

Una barra que se llena a medida que se hace el trabajo: `value` de `total`, dibujada con los caracteres de indicador
de DOS Navigator, `█` para la parte hecha y `▒` para el resto. Es tan larga como diga quien la coloca; el porcentaje
o la cuenta que vaya a su lado los escribe usted.

![Un cuadro de diálogo copiando archivos, su barra llena en dos quintos y 40% debajo](../../en/widgets/shots/progress-bar.svg)

## En el marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

Enlace `value` y `total` con lo que cuente el trabajo; la barra se repinta cada vez que cambia cualquiera de los dos.

## En Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

El trabajo hecho en un hilo informa en campos simples; cópielos a `value` en el bucle (con un temporizador o un evento
publicado), nunca desde el propio hilo.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `value` | `0` | Hasta dónde ha llegado el trabajo. |
| `total` | `0` | Hasta dónde llega. `0` o menos es un trabajo sin nada dentro, que se muestra como hecho. |
| `fraction` | calculado | Cuánto está hecho, de 0 a 1. |
| `percent` | calculado | Porcentaje entero, redondeado hacia abajo: 100 solo al terminar. |

| Propiedad de estilo | Predeterminado | Qué es |
|---|---|---|
| `chars` | `dos` | Los caracteres: `dos` (`█▒`) o `ascii` (`#.`). |
| parte `::done` | el estilo del widget | La parte hecha, para que una hoja la coloree aparte del resto. |

Su altura predeterminada es una fila. Sin un `tooltip` propio, al dejar el ratón sobre ella muestra exactamente
cuánto está hecho, de cuánto, y lo que queda.

## Véase también

- [`ProgressBar` en la referencia de la biblioteca](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) para un trabajo cuyo final no se puede saber
- [El bucle de eventos](../02-event-loop.md) para informar desde un hilo
