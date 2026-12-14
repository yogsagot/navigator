<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` ved siden av en datolinje, og `Calendar` den folder ut: Turbo Visions `TCalendarView` med en markør som velger. Knappen leser linjen sin etter `date_format`, åpner på den dagen (eller i dag), og skriver den valgte dagen tilbake med samme skrivemåte. Et [DateField](date-field.md) er en tekst, en linje og denne knappen i ett.

![En datolinje med kalenderen utfoldet, på mars 2026](../../en/widgets/shots/date-button.svg)

## I markering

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

`link` angir linjen knappen leser og fyller. Alt+Down i linjen folder ut kalenderen, slik et klikk på knappen gjør.

## I Python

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

`button.open()` folder ut kalenderen fra kode; den returnerer `Calendar`, eller `None` når linjen ikke kan ta en dato.

## Kalenderen

Kalenderen viser en måned: måneden og året mellom to piler på øverste rad, ukedagsnavnene, seks uker, og under dem dagen under markøren skrevet etter `date_format` -- det et valg vil skrive. Ukene begynner på mandag (`first_weekday`, eller `CalendarView.default_first_weekday` for alle kalendere). Et klikk på måneden eller året folder ut en liste over dem. `CalendarView` er det samme rutenettet uten ramme, for et eget vindu.

| `CalendarView`-egenskap | Standard | Hva den er |
|---|---|---|
| `day` | `2000-01-01` | Dagen under markøren; måneden som vises, er dens måned. |
| `first_weekday` | `0` | Første kolonnes ukedag: 0 er mandag, 6 er søndag. |
| `date_format` | `""` | Hvordan raden under ukene skriver dagen; tom gir ingen slik rad. |
| `system` | `"gregorian"` | Kalenderen rutenettet er i, en nøkkel i `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalenderen raden under ukene skriver dagen i. |
| `compact` | `False` | Bare ukene måneden har, med den skrevne raden rett under dem. |

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `link` | `None` | Linjen knappen leser og fyller. |
| `date_format` | `"%d-%m-%Y"` | Hvordan linjen skriver en dato, med `strftime`s direktiver. |

## Taster

I linjen:

| Tast | Hva den gjør |
|---|---|
| Alt+Down | Folder ut kalenderen |
| Up, Down | Endrer datoen med plassen under skrivemerket |

I kalenderen:

| Tast | Hva den gjør |
|---|---|
| Left, Right, Up, Down | En dag, en uke |
| PgUp, PgDn | En måned |
| Ctrl+PgUp, Ctrl+PgDn | Et år |
| Home, End | Månedens første og siste dag |
| T | I dag |
| M, Y | Folder ut listen over måneder eller år |
| Tab, Shift+Tab | Mellom dagene, måneden og året |
| Enter, Space | Velger dagen: den går inn i linjen |
| Esc | Lukker og lar linjen være som den var |

Et klikk på en dag velger den; et klikk på en pil, eller musehjulet, blar måneden.

## Se også

- [`DateButton` i bibliotekreferansen](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
