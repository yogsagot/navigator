<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` ob vrstici s časom in `TimePicker`, ki ga spusti: majhna številčnica z urami, minutami in sekundami drugo ob
drugem ter puščico nad in pod vsako. Gumb prebere svojo vrstico po `time_format`, se odpre na tem času (ali na
trenutnem) in izbrani čas zapiše nazaj v enakem zapisu. [TimeField](time-field.md) je napis, vrstica in ta gumb v
enem.

![Vrstica s časom s spuščenim izbirnikom časa na 09:30:00](../../en/widgets/shots/time-button.svg)

## V oznakah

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

`link` navede vrstico, ki jo gumb bere in izpolni. Alt+Down v vrstici spusti izbirnik časa, kot to stori klik na
gumb.

## V Pythonu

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

`button.open()` spusti izbirnik časa iz kode; vrne `TimePicker` ali `None`, ko vrstica ne more sprejeti časa.

## TimePicker

| Lastnost `TimePicker` | Privzeto | Kaj je |
|---|---|---|
| `values` | `(0, 0, 0)` | Ure, minute in sekunde, vedno v 24-urnem zapisu. |
| `column` | `0` | Katero od njih spreminjajo tipke: 0, 1 ali 2. |
| `seconds` | `True` | Ali so sekunde prikazane in se spreminjajo. |
| `twelve` | `False` | Ali je ura prikazana od 1 do 12, s stolpcem `am`/`pm` na koncu. |

Gumb nastavi `seconds` in `twelve` iz svoje oblike zapisa: `%S` pokaže sekunde, `%p` stolpec `am`/`pm`.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `link` | `None` | Vrstica, ki jo gumb bere in izpolni. |
| `time_format` | `"%H:%M:%S"` | Kako vrstica zapiše čas, z direktivami `strftime`. |

## Tipke

V vrstici:

| Tipka | Kaj naredi |
|---|---|
| Alt+Down | Spusti izbirnik časa |
| Up, Down | Spremeni čas za mesto pod kazalcem besedila |

V izbirniku časa:

| Tipka | Kaj naredi |
|---|---|
| Left, Right, Tab, Shift+Tab | Izbere ure, minute ali sekunde |
| Up, Down | Spremeni izbrano za ena, s kroženjem |
| PgUp, PgDn | Spremeni ga za deset |
| dve števki | Ga nastavita in preideta na naslednjega |
| N | Zdaj |
| A, P | Dopoldne ali popoldne, na 12-urni številčnici |
| Enter | Izbere: čas gre v vrstico |
| Esc | Zapre in pusti vrstico, kakršna je bila |

Klik na število ga izbere, klik na `▲` ali `▼` ga spremeni, kolesce miške nad številom pa spremeni tisto število.

## Glejte tudi

- [`TimeButton` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
