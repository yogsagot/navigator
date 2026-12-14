<!-- source: 2d50aa797923 -->
# DateButton

O `▐↓▌` ao lado de uma linha de data, e o `Calendar` que ele abre: o `TCalendarView` do Turbo Vision com um cursor que escolhe. O botão lê a sua linha segundo `date_format`, abre naquele dia (ou em hoje) e escreve de volta o dia escolhido com a mesma grafia. Um [DateField](date-field.md) é uma legenda, uma linha e este botão num só.

![Uma linha de data com o calendário aberto, em março de 2026](../../en/widgets/shots/date-button.svg)

## Na marcação

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` indica a linha que o botão lê e preenche. Alt+Down na linha abre o calendário, como faz um clique no botão.

## Em Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` abre o calendário pelo código; devolve o `Calendar`, ou `None` quando a linha não aceita uma data.

## O Calendar

O calendário mostra um mês: o mês e o ano entre duas setas na linha de cima, os nomes dos dias da semana, seis semanas e, abaixo delas, o dia sob o cursor escrito segundo `date_format` -- o que a escolha vai escrever. As semanas começam na segunda-feira (`first_weekday`, ou `CalendarView.default_first_weekday` para todos os calendários). Um clique no mês ou no ano abre uma lista deles. `CalendarView` é a mesma grade sem a moldura, para uma janela própria.

| Propriedade de `CalendarView` | Padrão | O que é |
|---|---|---|
| `day` | `2000-01-01` | O dia sob o cursor; o mês mostrado é o mês dele. |
| `first_weekday` | `0` | O dia da semana da primeira coluna: 0 é segunda-feira, 6 é domingo. |
| `date_format` | `""` | Como a linha abaixo das semanas escreve o dia; vazio, não há essa linha. |
| `system` | `"gregorian"` | O calendário em que a grade está, uma chave de `navml.calendars.SYSTEMS`. |
| `label` | `""` | O calendário em que a linha abaixo das semanas escreve o dia. |
| `compact` | `False` | Só as semanas que o mês tem, com a linha escrita logo abaixo delas. |

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `link` | `None` | A linha que o botão lê e preenche. |
| `date_format` | `"%d-%m-%Y"` | Como a linha escreve uma data, nas diretivas de `strftime`. |

## Teclas

Na linha:

| Tecla | O que faz |
|---|---|
| Alt+Down | Abre o calendário |
| Up, Down | Avança ou recua a data na posição sob o caret |

No calendário:

| Tecla | O que faz |
|---|---|
| Left, Right, Up, Down | Um dia, uma semana |
| PgUp, PgDn | Um mês |
| Ctrl+PgUp, Ctrl+PgDn | Um ano |
| Home, End | O primeiro e o último dia do mês |
| T | Hoje |
| M, Y | Abre a lista de meses ou de anos |
| Tab, Shift+Tab | Entre os dias, o mês e o ano |
| Enter, Space | Escolhe o dia: ele vai para a linha |
| Esc | Fecha, deixando a linha como estava |

Um clique num dia o escolhe; um clique numa seta, ou a roda do mouse, muda o mês.

## Veja também

- [`DateButton` na referência da biblioteca](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
