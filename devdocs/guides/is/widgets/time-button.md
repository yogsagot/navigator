<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` við hlið tímalínu, og `TimePicker` sem hann fellir niður: lítil klukkuskífa með klukkustundum, mínútum og
sekúndum hlið við hlið og ör fyrir ofan og neðan hvert. Hnappurinn les línuna sína eftir `time_format`, opnast á
þeim tíma (eða núna) og skrifar valinn tíma aftur inn með sama rithætti. [TimeField](time-field.md) er yfirskrift,
lína og þessi hnappur í einu.

![Tímalína með tímaveljarann felldan niður á 09:30:00](../../en/widgets/shots/time-button.svg)

## Í ívafi

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` nefnir línuna sem hnappurinn les og fyllir. Alt+Down í línunni fellir tímaveljarann niður, eins og smellur á
hnappinn gerir.

## Í Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` fellir tímaveljarann niður úr kóða; það skilar `TimePicker`, eða `None` þegar línan getur ekki tekið
við tíma.

## TimePicker

| Eiginleiki `TimePicker` | Sjálfgefið | Hvað hann er |
|---|---|---|
| `values` | `(0, 0, 0)` | Klukkustundir, mínútur og sekúndur, alltaf á 24 stunda klukku. |
| `column` | `0` | Hvert þeirra lyklarnir breyta: 0, 1 eða 2. |
| `seconds` | `True` | Hvort sekúndurnar eru sýndar og þeim breytt. |
| `twelve` | `False` | Hvort klukkustundin er sýnd frá 1 til 12, með `am`/`pm`-dálki síðast. |

Hnappurinn stillir `seconds` og `twelve` eftir sniði sínu: `%S` sýnir sekúndurnar, `%p` dálkinn `am`/`pm`.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `link` | `None` | Línan sem hnappurinn les og fyllir. |
| `time_format` | `"%H:%M:%S"` | Hvernig línan ritar tíma, með sniðtáknum `strftime`. |

## Lyklar

Í línunni:

| Lykill | Hvað hann gerir |
|---|---|
| Alt+Down | Fellir tímaveljarann niður |
| Up, Down | Breytir tímanum um það sæti sem er undir innsetningarbendlinum |

Í tímaveljaranum:

| Lykill | Hvað hann gerir |
|---|---|
| Left, Right, Tab, Shift+Tab | Velur klukkustundir, mínútur eða sekúndur |
| Up, Down | Breytir því valda um einn, hringinn í kring |
| PgUp, PgDn | Breytir því um tíu |
| tveir tölustafir | Stilla það og fara á það næsta |
| N | Núna |
| A, P | Fyrir eða eftir hádegi, á 12 stunda skífu |
| Enter | Velur: tíminn fer inn í línuna |
| Esc | Lokar og skilur línuna eftir eins og hún var |

Smellur á tölu velur hana, smellur á `▲` eða `▼` breytir henni, og músarhjólið yfir tölu breytir henni.

## Sjá einnig

- [`TimeButton` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
