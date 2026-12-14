<!-- source: 36b89890519f -->
# MaskedField

Um título e uma [MaskedLine](masked-line.md) lado a lado: dígitos em posições fixas, e nada mais. O formato de um
[Field](field.md), sem o botão de histórico.

![Um campo com máscara numa caixa de diálogo, contendo uma hora](../../en/widgets/shots/masked-field.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Em Python

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` alcança a linha de dentro (`field.entry.value`) nos dois sentidos.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `value` | `""` | O texto da linha (um alias de `entry.value`). |
| `label_text` | `""` | O título, com um trecho `~A~`. |
| `label_width` | `12` | As colunas que o título ocupa antes de a linha começar. |
| `mask` | `""` | O formato: `9` é a posição de um dígito, qualquer outra coisa é um literal. |
| `base` | `10` | Quais dígitos uma posição aceita, de `0` a `base - 1`. |
| `page_keys` | `True` | Se PgUp e PgDn avançam ou recuam a linha de dez em dez, ou passam adiante para fora. |
| `key` | `""` | O que o campo edita, por nome, para uma página que preenche e recolhe seus campos. |

Suas partes têm ids: `caption` (o `Label`) e `entry` (a `MaskedLine`).

## Teclas

Alt+letra põe o teclado na linha; todas as outras teclas são as da [MaskedLine](masked-line.md).

## Veja também

- [`MaskedField` na referência da biblioteca](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
