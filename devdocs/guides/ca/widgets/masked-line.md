<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Una línia amb llocs fixos per als dígits: una data, una hora, el mode d'un fitxer. Els separadors formen part de la
línia i no s'hi pot escriure a sobre; només hi entra un dígit, en un lloc pensat per a un. A sota hi ha una
[InputLine](input-line.md), de manera que ocupa el lloc on n'aniria una.

![Dues línies amb màscara en un quadre de diàleg: una data i un mode de fitxer en octal](../../en/widgets/shots/masked-line.svg)

## En marcatge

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

`mask` és la forma: `9` és el lloc d'un dígit, `A` el lloc de la `a` o la `p` de l'`am`/`pm` d'una hora de 12 hores, i
qualsevol altra cosa es pinta tal com és i se salta. `mask_for("%d-%m-%Y")` (al mateix mòdul) en deriva una d'un
format de `strftime`.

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

`value` és tot el text, separadors inclosos. Una línia buida es queda buida fins que hi entra un dígit; a partir
d'aleshores un lloc en blanc és un espai, així que comproveu `value` abans de llegir-lo com a data.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `mask` | `""` | La forma: `9` el lloc d'un dígit, `A` un lloc d'`am`/`pm`, qualsevol altra cosa un literal. |
| `base` | `10` | Quins dígits accepta un lloc, de `0` a `base - 1`; vuit per a un mode de fitxer. |
| `page_keys` | `True` | Si PgUp i PgDn fan avançar el lloc de deu en deu; desactivat, passen cap a fora. |
| `value` | `""` | El text, com el de la [InputLine](input-line.md). |

## Tecles

| Tecla | Què fa |
|---|---|
| Un dígit | Sobreescriu el lloc que hi ha sota el cursor de text; el cursor de text passa al següent |
| `a`, `p` | Estableix el lloc d'`am`/`pm`, sigui on sigui el cursor de text |
| Left, Right, Home, End | Es mou entre els llocs |
| Up, Down | Fa avançar el nombre que hi ha sota el cursor de text pel valor del lloc, amb arrossegament i volta |
| PgUp, PgDn | Avança deu vegades això |
| Delete, Backspace | Deixa en blanc el lloc que hi ha sota el cursor de text; Backspace després fa un pas enrere |
| Alt+Down | Desplega el selector del seu botó, en un [DateField](date-field.md) o un [TimeField](time-field.md) |

Qualsevol altra tecla es refusa, lletres i enganxaments inclosos, tret de les del mateix quadre de diàleg.

## Vegeu també

- [`MaskedLine` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
