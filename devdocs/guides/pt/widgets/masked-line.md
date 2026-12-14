<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Uma linha cujos dígitos têm lugares fixos: uma data, uma hora, o modo de um arquivo. Os separadores fazem parte da
linha e não podem ser sobrescritos; só entra um dígito, num lugar para um. Por baixo há uma
[InputLine](input-line.md), então ela fica onde uma ficaria.

![Duas linhas com máscara num diálogo: uma data e um modo de arquivo em octal](../../en/widgets/shots/masked-line.svg)

## Na marcação

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` é o formato: `9` é um lugar para um dígito, `A` um lugar para o `a` ou o `p` do `am`/`pm` de uma hora de 12
horas, e qualquer outra coisa é desenhada como é e pulada. `mask_for("%d-%m-%Y")` (no mesmo módulo) deriva uma
máscara de um formato de `strftime`.

## Em Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` é o texto inteiro, separadores incluídos. Uma linha vazia continua vazia até entrar um dígito; depois disso,
um lugar em branco é um espaço, então verifique `value` antes de lê-lo como data.

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `mask` | `""` | O formato: `9` o lugar de um dígito, `A` um lugar de `am`/`pm`, qualquer outra coisa um literal. |
| `base` | `10` | Que dígitos um lugar aceita, de `0` a `base - 1`; oito para o modo de um arquivo. |
| `page_keys` | `True` | Se PgUp e PgDn avançam o lugar de dez em dez; desligado, elas passam adiante, para fora. |
| `value` | `""` | O texto, como o de [InputLine](input-line.md). |

## Teclas

| Tecla | O que faz |
|---|---|
| Um dígito | Sobrescreve o lugar sob o cursor; o cursor segue para o próximo |
| `a`, `p` | Define o lugar de `am`/`pm`, onde quer que o cursor esteja |
| Left, Right, Home, End | Movem entre os lugares |
| Up, Down | Mudam o número sob o cursor pelo valor do lugar, com transporte e dando a volta |
| PgUp, PgDn | Mudam dez vezes isso |
| Delete, Backspace | Apagam o lugar sob o cursor; Backspace depois volta um passo |
| Alt+Down | Abre o seletor do seu botão, num [DateField](date-field.md) ou num [TimeField](time-field.md) |

Todas as outras teclas são recusadas, letras e colagens incluídas, exceto as do próprio diálogo.

## Veja também

- [`MaskedLine` na referência da biblioteca](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
