<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

En linje der sifrene har faste plasser: en dato, et klokkeslett, en filmodus. Skilletegnene er en del av linjen og
kan ikke skrives over; bare et siffer kommer inn, på en plass for et siffer. Under ligger en
[InputLine](input-line.md), så den står der en slik ville stått.

![To maskerte linjer i en dialogboks: en dato og en oktal filmodus](../../en/widgets/shots/masked-line.svg)

## I markering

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

`mask` er formen: `9` er en plass for et siffer, `A` en plass for `a` eller `p` i en 12-timers tids `am`/`pm`, og
alt annet tegnes som seg selv og hoppes over. `mask_for("%d-%m-%Y")` (i samme modul) avleder en fra et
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

`value` er hele teksten, skilletegn medregnet. En tom linje forblir tom til et siffer kommer inn; etter det er en tom
plass et mellomrom, så kontroller `value` før du leser den som en dato.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `mask` | `""` | Formen: `9` en siffers plass, `A` en `am`/`pm`-plass, alt annet en literal. |
| `base` | `10` | Hvilke sifre en plass tar, `0` til `base - 1`; åtte for en filmodus. |
| `page_keys` | `True` | Om PgUp og PgDn endrer plassen med ti; av, sendes de videre utover. |
| `value` | `""` | Teksten, som hos [InputLine](input-line.md). |

## Taster

| Tast | Hva den gjør |
|---|---|
| Et siffer | Overskriver plassen under skrivemerket (caret); skrivemerket går videre til den neste |
| `a`, `p` | Setter `am`/`pm`-plassen, uansett hvor skrivemerket er |
| Left, Right, Home, End | Flytter mellom plassene |
| Up, Down | Endrer tallet under skrivemerket med plassens verdi, med mente og rundt |
| PgUp, PgDn | Endrer med ti ganger det |
| Delete, Backspace | Tømmer plassen under skrivemerket; Backspace går deretter et steg tilbake |
| Alt+Down | Folder ut velgeren til knappen sin, i en [DateField](date-field.md) eller en [TimeField](time-field.md) |

Alle andre taster avvises, bokstaver og innliming medregnet, bortsett fra dialogboksens egne.

## Se også

- [`MaskedLine` i bibliotekreferansen](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
