<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Riadok, ktorého číslice majú pevné miesta: dátum, čas, režim súboru. Oddeľovače sú súčasťou riadka a nedajú sa
prepísať; vložiť sa dá len číslica, a to na miesto pre ňu. Pod ním je [InputLine](input-line.md), takže stojí tam,
kde by stál on.

![Dva maskované riadky v dialógovom okne: dátum a osmičkový režim súboru](../../en/widgets/shots/masked-line.svg)

## V značkovaní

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

`mask` je tvar: `9` je miesto pre číslicu, `A` miesto pre `a` alebo `p` z `am`/`pm` 12-hodinového času a čokoľvek
iné sa vykreslí ako je a preskočí sa. `mask_for("%d-%m-%Y")` (v tom istom module) odvodí masku z formátu
`strftime`.

## V Pythone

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

`value` je celý text vrátane oddeľovačov. Prázdny riadok zostane prázdny, kým sa doň nevloží číslica; potom je
prázdne miesto medzera, preto `value` skontrolujte skôr, než ho prečítate ako dátum.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `mask` | `""` | Tvar: `9` miesto pre číslicu, `A` miesto pre `am`/`pm`, čokoľvek iné doslovný znak. |
| `base` | `10` | Ktoré číslice miesto prijíma, `0` až `base - 1`; osem pre režim súboru. |
| `page_keys` | `True` | Či PgUp a PgDn menia miesto po desiatich; ak je vypnuté, posúvajú sa ďalej von. |
| `value` | `""` | Text, ako pri [InputLine](input-line.md). |

## Klávesy

| Kláves | Čo robí |
|---|---|
| Číslica | Prepíše miesto pod textovým kurzorom; textový kurzor prejde na ďalšie |
| `a`, `p` | Nastaví miesto `am`/`pm`, nech je textový kurzor kdekoľvek |
| Left, Right, Home, End | Presun medzi miestami |
| Up, Down | Zmení číslo pod textovým kurzorom o hodnotu miesta, s prenosom a pretečením dookola |
| PgUp, PgDn | Zmení o desaťnásobok |
| Delete, Backspace | Vyprázdni miesto pod textovým kurzorom; Backspace potom ustúpi späť |
| Alt+Down | Rozbalí výber svojho tlačidla v [DateField](date-field.md) alebo [TimeField](time-field.md) |

Každý iný kláves je odmietnutý, vrátane písmen a vloženia, okrem klávesov samotného dialógového okna.

## Pozri tiež

- [`MaskedLine` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
