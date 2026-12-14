<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Una línea cuyos dígitos tienen posiciones fijas: una fecha, una hora, el modo de un archivo. Los separadores forman
parte de la línea y no se pueden sobrescribir; solo entra un dígito, y en una posición destinada a uno. Por debajo es
una [InputLine](input-line.md), así que se coloca donde iría una.

![Dos líneas con máscara en un cuadro de diálogo: una fecha y un modo de archivo en octal](../../en/widgets/shots/masked-line.svg)

## En el marcado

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

`mask` es la forma: `9` es una posición para un dígito, `A` una posición para la `a` o la `p` del `am`/`pm` de una
hora de 12 horas, y cualquier otra cosa se pinta tal cual y se salta. `mask_for("%d-%m-%Y")` (en el mismo módulo)
deriva una de un formato de `strftime`.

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

`value` es el texto entero, separadores incluidos. Una línea vacía sigue vacía hasta que entra un dígito; a partir de
ahí, una posición en blanco es un espacio, así que compruebe `value` antes de leerlo como una fecha.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `mask` | `""` | La forma: `9` la posición de un dígito, `A` una posición de `am`/`pm`, cualquier otra cosa un literal. |
| `base` | `10` | Qué dígitos admite una posición, de `0` a `base - 1`; ocho para un modo de archivo. |
| `page_keys` | `True` | Si PgUp y PgDn avanzan la posición de diez en diez; desactivado, pasan hacia fuera. |
| `value` | `""` | El texto, como el de [InputLine](input-line.md). |

## Teclas

| Tecla | Qué hace |
|---|---|
| Un dígito | Sobrescribe la posición bajo el cursor de texto; el cursor pasa a la siguiente |
| `a`, `p` | Fija la posición de `am`/`pm`, esté donde esté el cursor de texto |
| Left, Right, Home, End | Se mueven entre las posiciones |
| Up, Down | Cambian el número bajo el cursor de texto en el valor de la posición, con acarreo y vuelta al principio |
| PgUp, PgDn | Cambian en diez veces eso |
| Delete, Backspace | Dejan en blanco la posición bajo el cursor de texto; después Backspace retrocede |
| Alt+Down | Despliega el selector de su botón, en un [DateField](date-field.md) o un [TimeField](time-field.md) |

Cualquier otra tecla se rechaza, letras y pegados incluidos, salvo las del propio cuadro de diálogo.

## Véase también

- [`MaskedLine` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
