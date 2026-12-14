<!-- source: 9a294b3f4fbf -->
# DateField

Um título, uma linha com uma data e o botão `▐↓▌`, que abre um calendário para escolher uma: um
[Field](field.md) cujo botão de histórico é um [DateButton](date-button.md). A linha é uma
[MaskedLine](masked-line.md) com dígitos nas posições que `date_format` lhes dá.

![Um campo de data com 15-03-2026 numa caixa de diálogo](../../en/widgets/shots/date-field.svg)

## Na marcação

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

Ao contrário de um [Field](field.md), um `DateField` não tem altura própria: escreva `height: 1`. `value` é o texto da
linha, na grafia de `date_format`. Dê o valor inicial pelo Python (`dialog.due.value = "15-03-2026"`) e leia-o de volta
do mesmo jeito; `datetime.datetime.strptime(value, format)` o transforma numa data.

## Em Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `label_text` | `""` | O título, com um trecho `~A~`. |
| `label_width` | `12` | Quantas colunas o título ocupa antes de a linha começar. |
| `date_format` | `"%d-%m-%Y"` | Como a linha escreve uma data, com as diretivas de `strftime`. |
| `value` | `""` | O texto da linha (um alias do `value` de sua `MaskedLine`). |

Seus filhos têm ids: `caption` (o [Label](label.md)), `entry` (a [MaskedLine](masked-line.md)) e `picker`
(o [DateButton](date-button.md)).

## Teclas

| Tecla | O que faz |
|---|---|
| dígitos | Digitados sobre as posições que o formato lhes dá |
| Up, Down | Avançam ou recuam a data pela posição sob o cursor: um dia ou dez, um mês ou dez, um ano até mil |
| Alt+Down | Abre o calendário |
| Alt+letra | A letra marcada no título leva o foco à linha |

O avanço transporta como um calendário: `31-10-2026` mais um dia é `01-11-2026`.

## Veja também

- [`DateField` na referência da biblioteca](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
