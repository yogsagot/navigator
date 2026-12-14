<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Een regel waarvan de cijfers vaste plaatsen hebben: een datum, een tijd, een bestandsmodus. De scheidingstekens horen bij de regel en kunnen niet worden overschreven; alleen een cijfer komt erin, op een plaats voor een cijfer. Daaronder een [InputLine](input-line.md), zodat hij staat waar een invoerregel zou staan.

![Twee gemaskeerde regels in een dialoogvenster: een datum en een octale bestandsmodus](../../en/widgets/shots/masked-line.svg)

## In opmaak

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

`mask` is de vorm: `9` is een plaats voor een cijfer, `A` een plaats voor de `a` of `p` van `am`/`pm` in een 12-uurstijd, en al het andere wordt als zichzelf getekend en overgeslagen. `mask_for("%d-%m-%Y")` (in dezelfde module) leidt er een af uit een `strftime`-formaat.

## In Python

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

`value` is de hele tekst, scheidingstekens inbegrepen. Een lege regel blijft leeg tot er een cijfer in komt; daarna is een lege plaats een spatie, dus controleer `value` voordat u het als datum leest.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `mask` | `""` | De vorm: `9` de plaats van een cijfer, `A` een `am`/`pm`-plaats, al het andere letterlijk. |
| `base` | `10` | Welke cijfers een plaats aanneemt, `0` tot `base - 1`; acht voor een bestandsmodus. |
| `page_keys` | `True` | Of PgUp en PgDn de plaats met tien verhogen of verlagen; uit, dan gaan ze naar buiten door. |
| `value` | `""` | De tekst, zoals die van [InputLine](input-line.md). |

## Toetsen

| Toets | Wat het doet |
|---|---|
| Een cijfer | Overschrijft de plaats onder de invoerpositie; de invoerpositie gaat door naar de volgende |
| `a`, `p` | Zet de `am`/`pm`-plaats, waar de invoerpositie ook staat |
| Left, Right, Home, End | Gaat tussen de plaatsen |
| Up, Down | Verhoogt of verlaagt het getal onder de invoerpositie met de waarde van de plaats, met overdracht en rondlopen |
| PgUp, PgDn | Verhoogt of verlaagt met tien keer zoveel |
| Delete, Backspace | Maakt de plaats onder de invoerpositie leeg; Backspace gaat daarna een stap terug |
| Alt+Down | Klapt de kiezer van zijn knop open, in een [DateField](date-field.md) of een [TimeField](time-field.md) |

Elke andere toets wordt geweigerd, letters en plakken inbegrepen, behalve die van het dialoogvenster zelf.

## Zie ook

- [`MaskedLine` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
