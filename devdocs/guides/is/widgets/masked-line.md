<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Lína þar sem tölustafirnir hafa fasta staði: dagsetning, tími, skráarhamur. Skiltáknin eru hluti línunnar og ekki
hægt að skrifa yfir þau; aðeins tölustafur kemst inn, á stað sem ætlaður er einum slíkum. Undir niðri er hún
[InputLine](input-line.md), svo að hún situr þar sem slík lína myndi sitja.

![Tvær grímulínur í svarglugga: dagsetning og áttundarkerfis-skráarhamur](../../en/widgets/shots/masked-line.svg)

## Í ívafi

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

`mask` er lögunin: `9` er staður fyrir tölustaf, `A` staður fyrir `a` eða `p` í `am`/`pm` 12 tíma klukku, og allt
annað er teiknað eins og það er og hoppað yfir það. `mask_for("%d-%m-%Y")` (í sömu einingu) leiðir eitt slíkt af
`strftime` sniði.

## Í Python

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

`value` er allur textinn, skiltákn meðtalin. Tóm lína helst tóm þar til tölustafur kemur inn; eftir það er auður
staður bil, svo að athugaðu `value` áður en þú lest hann sem dagsetningu.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `mask` | `""` | Lögunin: `9` staður tölustafs, `A` staður fyrir `am`/`pm`, allt annað bókstaflegt. |
| `base` | `10` | Hvaða tölustafi staður tekur, `0` til `base - 1`; átta fyrir skráarham. |
| `page_keys` | `True` | Hvort PgUp og PgDn breyta staðnum um tíu; af fara þeir áfram út á við. |
| `value` | `""` | Textinn, eins og hjá [InputLine](input-line.md). |

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Tölustafur | Skrifar yfir staðinn undir innsetningarbendlinum; bendillinn fer áfram á þann næsta |
| `a`, `p` | Stillir `am`/`pm` staðinn, hvar sem bendillinn er |
| Left, Right, Home, End | Færa á milli staðanna |
| Up, Down | Breyta tölunni undir bendlinum um gildi staðarins, með geymslu og hringferli |
| PgUp, PgDn | Breyta um tíföld það |
| Delete, Backspace | Tæma staðinn undir bendlinum; Backspace færir sig svo eitt aftur |
| Alt+Down | Fellir niður valglugga hnappsins, í [DateField](date-field.md) eða [TimeField](time-field.md) |

Öllum öðrum lyklum er hafnað, bókstöfum og límingu meðtöldum, nema lyklum svargluggans sjálfs.

## Sjá einnig

- [`MaskedLine` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
