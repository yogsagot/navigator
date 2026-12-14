<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` ob vrstici z datumom in `Calendar`, ki ga spusti: `TCalendarView` iz Turbo Visiona s kazalcem, ki izbira. Gumb
prebere svojo vrstico po `date_format`, se odpre na tem dnevu (ali na današnjem) in izbrani dan zapiše nazaj v enakem
zapisu. [DateField](date-field.md) je napis, vrstica in ta gumb v enem.

![Vrstica z datumom s spuščenim koledarjem na marcu 2026](../../en/widgets/shots/date-button.svg)

## V oznakah

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` navede vrstico, ki jo gumb bere in izpolni. Alt+Down v vrstici spusti koledar, kot to stori klik na gumb.

## V Pythonu

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` spusti koledar iz kode; vrne `Calendar` ali `None`, ko vrstica ne more sprejeti datuma.

## Calendar

Koledar kaže mesec: mesec in leto med dvema puščicama v zgornji vrstici, imena dni v tednu, šest tednov, pod njimi pa
dan pod kazalcem, zapisan po `date_format` -- tisto, kar bo izbira zapisala. Tedni se začnejo s ponedeljkom
(`first_weekday` ali `CalendarView.default_first_weekday` za vse koledarje). Klik na mesec ali leto spusti njihov
seznam. `CalendarView` je ista mreža brez okvira, za lastno okno.

| Lastnost `CalendarView` | Privzeto | Kaj je |
|---|---|---|
| `day` | `2000-01-01` | Dan pod kazalcem; prikazani mesec je njegov mesec. |
| `first_weekday` | `0` | Dan v tednu prvega stolpca: 0 je ponedeljek, 6 je nedelja. |
| `date_format` | `""` | Kako vrstica pod tedni zapiše dan; če je prazno, te vrstice ni. |
| `system` | `"gregorian"` | Koledar, v katerem je mreža, ključ v `navml.calendars.SYSTEMS`. |
| `label` | `""` | Koledar, v katerem vrstica pod tedni zapiše dan. |
| `compact` | `False` | Samo tedni, ki jih mesec ima, z zapisano vrstico tik pod njimi. |

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `link` | `None` | Vrstica, ki jo gumb bere in izpolni. |
| `date_format` | `"%d-%m-%Y"` | Kako vrstica zapiše datum, z direktivami `strftime`. |

## Tipke

V vrstici:

| Tipka | Kaj naredi |
|---|---|
| Alt+Down | Spusti koledar |
| Up, Down | Spremeni datum za mesto pod kazalcem besedila |

V koledarju:

| Tipka | Kaj naredi |
|---|---|
| Left, Right, Up, Down | Dan, teden |
| PgUp, PgDn | Mesec |
| Ctrl+PgUp, Ctrl+PgDn | Leto |
| Home, End | Prvi in zadnji dan meseca |
| T | Danes |
| M, Y | Spusti seznam mesecev ali let |
| Tab, Shift+Tab | Med dnevi, mesecem in letom |
| Enter, Space | Izbere dan: ta gre v vrstico |
| Esc | Zapre in pusti vrstico, kakršna je bila |

Klik na dan ga izbere; klik na puščico ali kolesce miške obrne mesec.

## Glejte tudi

- [`DateButton` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
