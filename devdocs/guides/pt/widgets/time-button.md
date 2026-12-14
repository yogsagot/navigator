<!-- source: 5f9aca1879be -->
# TimeButton

O `▐↓▌` ao lado de uma linha de hora, e o `TimePicker` que ele abre: um pequeno mostrador com as horas, os minutos e os segundos lado a lado e uma seta acima e abaixo de cada um. O botão lê a sua linha segundo `time_format`, abre naquela hora (ou em agora) e escreve de volta a hora escolhida com a mesma grafia. Um [TimeField](time-field.md) é uma legenda, uma linha e este botão num só.

![Uma linha de hora com o seletor aberto em 09:30:00](../../en/widgets/shots/time-button.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` indica a linha que o botão lê e preenche. Alt+Down na linha abre o seletor, como faz um clique no botão.

## Em Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` abre o seletor pelo código; devolve o `TimePicker`, ou `None` quando a linha não aceita uma hora.

## O TimePicker

| Propriedade de `TimePicker` | Padrão | O que é |
|---|---|---|
| `values` | `(0, 0, 0)` | As horas, os minutos e os segundos, sempre em 24 horas. |
| `column` | `0` | Qual deles as teclas avançam: 0, 1 ou 2. |
| `seconds` | `True` | Se os segundos são mostrados e avançados. |
| `twelve` | `False` | Se a hora é mostrada de 1 a 12, com uma coluna `am`/`pm` por último. |

O botão define `seconds` e `twelve` a partir do formato: `%S` mostra os segundos, `%p` a coluna `am`/`pm`.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `link` | `None` | A linha que o botão lê e preenche. |
| `time_format` | `"%H:%M:%S"` | Como a linha escreve uma hora, nas diretivas de `strftime`. |

## Teclas

Na linha:

| Tecla | O que faz |
|---|---|
| Alt+Down | Abre o seletor |
| Up, Down | Avança ou recua a hora na posição sob o caret |

No seletor:

| Tecla | O que faz |
|---|---|
| Left, Right, Tab, Shift+Tab | Escolhe as horas, os minutos ou os segundos |
| Up, Down | Avança ou recua o escolhido em um, dando a volta |
| PgUp, PgDn | Avança ou recua em dez |
| dois dígitos | Define o valor e passa para o seguinte |
| N | Agora |
| A, P | Manhã ou tarde, num mostrador de 12 horas |
| Enter | Escolhe: a hora vai para a linha |
| Esc | Fecha, deixando a linha como estava |

Um clique num número o escolhe, um clique no `▲` ou no `▼` o avança ou recua, e a roda do mouse sobre um número muda esse número.

## Veja também

- [`TimeButton` na referência da biblioteca](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
