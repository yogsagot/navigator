<!-- source: 2238d4e7a151 -->
# TimeField

Uma legenda, uma linha com uma hora e o botão `▐↓▌` que abre um mostrador de relógio para escolher uma: um
[Field](field.md) cujo botão de histórico é um [TimeButton](time-button.md). A linha é uma
[MaskedLine](masked-line.md) com dígitos nas posições que `time_format` lhes dá.

![Um campo de hora com 09:30:00 em uma caixa de diálogo](../../en/widgets/shots/time-field.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Como um [DateField](date-field.md), um `TimeField` não tem altura própria: escreva `height: 1`. `value` é o texto da
linha na grafia de `time_format`; defina-o depois que o campo estiver montado.

Um formato de 12 horas (`%I:%M %p`) é lido e escrito com `am`/`pm`; um formato sem `%S` deixa os segundos de fora
também no mostrador.

## Em Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `label_text` | `""` | A legenda, com uma sequência `~A~`. |
| `label_width` | `12` | Quantas colunas a legenda ocupa antes de a linha começar. |
| `time_format` | `"%H:%M:%S"` | Como a linha escreve uma hora, com as diretivas de `strftime`. |
| `value` | `""` | O texto na linha (um alias do `value` da sua `MaskedLine`). |

Os seus filhos têm ids: `caption` (o [Label](label.md)), `entry` (a [MaskedLine](masked-line.md)) e `picker`
(o [TimeButton](time-button.md)).

## Teclas

| Tecla | O que faz |
|---|---|
| dígitos | Digitados sobre as posições que o formato lhes dá |
| Up, Down | Avança ou recua a hora pela posição sob o cursor de texto, dando a volta no dia |
| Alt+Down | Abre o mostrador de relógio |
| Alt+letra | A letra marcada da legenda dá o foco à linha |

O avanço transporta como um relógio: `23:59:30` mais um minuto é `00:00:30`.

## Veja também

- [`TimeField` na referência da biblioteca](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
