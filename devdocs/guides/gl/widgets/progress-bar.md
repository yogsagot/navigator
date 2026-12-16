<!-- source: 78e589ee2582 -->
# ProgressBar

Unha barra que se enche a medida que se fai o traballo: `value` de `total`, debuxada cos caracteres do indicador de
DOS Navigator, `█` para a parte feita e `▒` para o resto. Ten o longo que diga quen a coloca; a porcentaxe ou un
reconto ao lado escríbeos vostede.

![Unha caixa de diálogo copiando ficheiros, a súa barra chea en dous quintos e 40% debaixo](../../en/widgets/shots/progress-bar.svg)

## En marcado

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

Vincule `value` e `total` ao que conte o traballo; a barra repíntase cando cambia calquera dos dous.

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

O traballo feito nun fío informa en campos simples; cópieos a `value` no bucle (cun temporizador ou cun evento
enviado), nunca desde o propio fío.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `value` | `0` | Ata onde chegou o traballo. |
| `total` | `0` | Ata onde vai. `0` ou menos é un traballo sen nada dentro, mostrado como feito. |
| `fraction` | calculado | Canto está feito, de 0 a 1. |
| `percent` | calculado | Porcentaxe enteira, redondeada cara a abaixo: 100 só cando terminou. |

| Propiedade de estilo | Por defecto | Que é |
|---|---|---|
| `chars` | `dos` | Os caracteres: `dos` (`█▒`) ou `ascii` (`#.`). |
| Parte `::done` | o estilo do widget | A parte feita, para que unha folla a colore á parte do resto. |

A súa altura é dunha fila por defecto. Sen `tooltip` propio, deixar o rato parado enriba mostra exactamente canto está
feito, de canto, e canto queda.

## Vexa tamén

- [`ProgressBar` na referencia da biblioteca](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) para un traballo cuxo final non se pode saber
- [O bucle de eventos](../02-event-loop.md) para informar desde un fío
