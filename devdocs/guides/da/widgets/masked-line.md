<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

En linje, hvis cifre har faste pladser: en dato, et klokkeslæt, en filtilstand. Skilletegnene er en del af linjen og
kan ikke overskrives; kun et ciffer kommer ind, på en plads til et. Nedenunder er den en [InputLine](input-line.md),
så den står, hvor en sådan ville stå.

![To maskerede linjer i en dialogboks: en dato og en oktal filtilstand](../../en/widgets/shots/masked-line.svg)

## I markup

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

`mask` er formen: `9` er en plads til et ciffer, `A` en plads til `a` eller `p` i et 12-timers klokkeslæts `am`/`pm`,
og alt andet tegnes som sig selv og springes over. `mask_for("%d-%m-%Y")` (i samme modul) udleder en fra et
`strftime`-format.

## I Python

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

`value` er hele teksten, skilletegn medregnet. En tom linje forbliver tom, indtil et ciffer kommer ind; derefter er en
tom plads et mellemrum, så kontrollér `value`, før du læser den som en dato.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `mask` | `""` | Formen: `9` en plads til et ciffer, `A` en `am`/`pm`-plads, alt andet en konstant. |
| `base` | `10` | Hvilke cifre en plads tager, `0` til `base - 1`; otte for en filtilstand. |
| `page_keys` | `True` | Om PgUp og PgDn ændrer pladsen med ti; slået fra sendes de videre udad. |
| `value` | `""` | Teksten, som [InputLine](input-line.md)s. |

## Taster

| Tast | Hvad den gør |
|---|---|
| Et ciffer | Overskriver pladsen under caret'en (tekstmarkøren); caret'en går videre til den næste |
| `a`, `p` | Sætter `am`/`pm`-pladsen, uanset hvor caret'en er |
| Left, Right, Home, End | Flyt mellem pladserne |
| Up, Down | Ændr tallet under caret'en med pladsens værdi, med mente og rundt igen |
| PgUp, PgDn | Ændr med ti gange så meget |
| Delete, Backspace | Gør pladsen under caret'en tom; Backspace går derefter et skridt tilbage |
| Alt+Down | Folder knappens vælger ud, i en [DateField](date-field.md) eller en [TimeField](time-field.md) |

Alle andre taster afvises, bogstaver og indsættelser medregnet, bortset fra dialogboksens egne.

## Se også

- [`MaskedLine` i biblioteksreferencen](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
