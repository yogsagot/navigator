<!-- source: b45439e2b546 -->
# Spinner

Uma célula que gira enquanto um trabalho continua: para trabalho cujo fim não se pode prever, de modo que uma caixa
dizendo *Reading file* não pareça um programa travado. Ela avança sozinha, a cada `interval` milissegundos, enquanto
está na tela.

![Uma caixa lendo um arquivo, um spinner girando ao lado da sua mensagem](../../en/widgets/shots/spinner.svg)

## Na marcação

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

## Em Python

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

Ele começa a girar quando é montado e para quando é removido: nada a iniciar ou parar à mão. Defina `interval` como
`0` para deixá-lo parado, ou oculte-o (`visible`) quando o trabalho terminar.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `interval` | `100` | Milissegundos entre quadros; `0` ou menos o deixa parado. |
| `frame` | `0` | Qual quadro está aparecendo; conta para sempre, e a célula o mostra módulo o tamanho do conjunto. |

| Propriedade de estilo | Padrão | O que é |
|---|---|---|
| `frames` | `auto` | Os caracteres pelos quais ele gira: `auto` e `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) ou `ascii`. |

Os seus próprios valores são atribuídos depois da construção (`spinner.interval = 0`), não passados como argumentos
nomeados.

## Veja também

- [`Spinner` na referência da biblioteca](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) para trabalho cuja duração é conhecida
- [Timer](timer.md), que roda no mesmo relógio
