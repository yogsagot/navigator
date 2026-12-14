<!-- source: 78e589ee2582 -->
# ProgressBar

Uma barra que se enche à medida que o trabalho é feito: `value` de `total`, desenhada com os caracteres de medidor do
DOS Navigator, `█` para a parte feita e `▒` para o resto. Ela tem o comprimento que quem a posiciona disser; a
porcentagem ou uma contagem ao lado fica por sua conta.

![Um diálogo copiando arquivos, com a barra dois quintos cheia e 40% embaixo](../../en/widgets/shots/progress-bar.svg)

## Na marcação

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

Vincule `value` e `total` ao que conta o trabalho; a barra é redesenhada sempre que um dos dois muda.

## Em Python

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

Um trabalho feito numa thread informa o progresso em campos simples; copie-os para `value` no loop (um timer ou um
evento enviado), nunca a partir da própria thread.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `value` | `0` | Até onde o trabalho chegou. |
| `total` | `0` | Até onde ele vai. `0` ou menos é um trabalho sem nada dentro, mostrado como concluído. |
| `fraction` | computado | Quanto está feito, de 0 a 1. |
| `percent` | computado | A porcentagem inteira, arredondada para baixo: 100 só quando terminou. |

| Propriedade de estilo | Padrão | O que é |
|---|---|---|
| `chars` | `dos` | Os caracteres: `dos` (`█▒`) ou `ascii` (`#.`). |
| parte `::done` | o estilo do widget | A parte feita, para uma folha colori-la separada do resto. |

Sua altura padrão é uma linha. Sem uma `tooltip` própria, deixar o mouse parado sobre ela mostra exatamente quanto
está feito, de quanto, e o que falta.

## Veja também

- [`ProgressBar` na referência da biblioteca](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) para um trabalho cujo fim não se pode prever
- [O loop de eventos](../02-event-loop.md) para informar o progresso a partir de uma thread
