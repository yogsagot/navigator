<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

En rad vars siffror har fasta platser: ett datum, en tid, ett filläge. Avgränsarna är en del av raden och går inte
att skriva över; bara en siffra går in, på en plats för en siffra. Under ytan en [InputLine](input-line.md), så den
står där en sådan skulle stå.

![Två maskerade rader i en dialogruta: ett datum och ett oktalt filläge](../../en/widgets/shots/masked-line.svg)

## I märkspråket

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

`mask` är formen: `9` är en plats för en siffra, `A` en plats för `a` eller `p` i en 12-timmarstids `am`/`pm`, och
allt annat ritas som sig självt och hoppas över. `mask_for("%d-%m-%Y")` (i samma modul) härleder en från ett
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

`value` är hela texten, avgränsarna inräknade. En tom rad förblir tom tills en siffra går in; därefter är en tom plats
ett blanksteg, så kontrollera `value` innan du läser det som ett datum.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `mask` | `""` | Formen: `9` en siffras plats, `A` en `am`/`pm`-plats, allt annat en literal. |
| `base` | `10` | Vilka siffror en plats tar, `0` till `base - 1`; åtta för ett filläge. |
| `page_keys` | `True` | Om PgUp och PgDn stegar platsen med tio; avstängt går de vidare utåt. |
| `value` | `""` | Texten, som i [InputLine](input-line.md). |

## Tangenter

| Tangent | Vad den gör |
|---|---|
| En siffra | Skriver över platsen under textmarkören; textmarkören går vidare till nästa |
| `a`, `p` | Sätter `am`/`pm`-platsen, var textmarkören än står |
| Left, Right, Home, End | Flyttar mellan platserna |
| Up, Down | Stegar talet under textmarkören med platsens värde, med minnessiffra och omslag |
| PgUp, PgDn | Stegar med tio gånger det |
| Delete, Backspace | Tömmer platsen under textmarkören; Backspace stegar sedan bakåt |
| Alt+Down | Fäller ut knappens väljare, i en [DateField](date-field.md) eller en [TimeField](time-field.md) |

Alla andra tangenter avvisas, bokstäver och inklistringar inräknade, utom dialogrutans egna.

## Se även

- [`MaskedLine` i biblioteksreferensen](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
