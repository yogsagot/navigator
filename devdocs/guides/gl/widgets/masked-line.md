<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Unha liña cuxos díxitos teñen posicións fixas: unha data, unha hora, un modo de ficheiro. Os separadores forman parte
da liña e non se poden sobrescribir; só entra un díxito, nunha posición para un. Por debaixo é unha
[InputLine](input-line.md), así que se coloca onde iría unha.

![Dúas liñas con máscara nunha caixa de diálogo: unha data e un modo de ficheiro en octal](../../en/widgets/shots/masked-line.svg)

## En marcado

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

`mask` é a forma: `9` é a posición dun díxito, `A` a posición para o `a` ou o `p` do `am`/`pm` dunha hora de 12 horas,
e calquera outra cousa píntase tal cal e sáltase. `mask_for("%d-%m-%Y")` (no mesmo módulo) deriva unha dun formato de
`strftime`.

## En Python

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

`value` é o texto enteiro, separadores incluídos. Unha liña baleira segue baleira ata que entra un díxito; despois
diso, unha posición en branco é un espazo, así que comprobe `value` antes de lelo como data.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `mask` | `""` | A forma: `9` a posición dun díxito, `A` unha posición de `am`/`pm`, calquera outra cousa un literal. |
| `base` | `10` | Que díxitos admite unha posición, de `0` a `base - 1`; oito para un modo de ficheiro. |
| `page_keys` | `True` | Se PgUp e PgDn cambian a posición de dez en dez; desactivado, pasan cara a fóra. |
| `value` | `""` | O texto, como o de [InputLine](input-line.md). |

## Teclas

| Tecla | Que fai |
|---|---|
| Un díxito | Sobrescribe a posición baixo o cursor de texto; o cursor pasa á seguinte |
| `a`, `p` | Establece a posición de `am`/`pm`, estea onde estea o cursor de texto |
| Left, Right, Home, End | Moverse entre as posicións |
| Up, Down | Cambia o número baixo o cursor de texto no valor da posición, levando e dando a volta |
| PgUp, PgDn | Cambia dez veces iso |
| Delete, Backspace | Deixa en branco a posición baixo o cursor de texto; Backspace despois retrocede |
| Alt+Down | Desprega o selector do seu botón, nun [DateField](date-field.md) ou nun [TimeField](time-field.md) |

Calquera outra tecla rexéitase, letras e texto pegado incluídos, agás as da propia caixa de diálogo.

## Vexa tamén

- [`MaskedLine` na referencia da biblioteca](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
