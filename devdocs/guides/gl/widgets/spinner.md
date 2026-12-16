<!-- source: b45439e2b546 -->
# Spinner

Unha cela que xira mentres se traballa: para un traballo cuxo final non se pode prever, de modo que unha caixa que
di *Lendo o ficheiro* non pareza un programa colgado. Avanza por si mesma, cada `interval` milisegundos, mentres está
na pantalla.

![Unha caixa lendo un ficheiro, cun indicador xiratorio xirando xunto á súa mensaxe](../../en/widgets/shots/spinner.svg)

## En marcado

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

Comeza a xirar cando se monta e detense cando se retira: non hai nada que iniciar nin deter a man. Poña `interval`
a `0` para detelo, ou ocúlteo (`visible`) unha vez rematado o traballo.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `interval` | `100` | Milisegundos entre fotogramas; `0` ou menos deteno. |
| `frame` | `0` | Que fotograma se mostra; conta cara arriba indefinidamente, e a cela mostra o módulo da lonxitude do conxunto. |

| Propiedade de estilo | Por defecto | Que é |
|---|---|---|
| `frames` | `auto` | Os caracteres polos que xira: `auto` e `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) ou `ascii`. |

Os seus propios valores asígnanse despois da construción (`spinner.interval = 0`), non se pasan como argumentos por
palabra clave.

## Vexa tamén

- [`Spinner` na referencia da biblioteca](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) para un traballo de lonxitude coñecida
- [Timer](timer.md), que funciona co mesmo reloxo
