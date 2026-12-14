<!-- source: 2d50aa797923 -->
# DateButton

Tlačidlo `▐↓▌` vedľa riadku s dátumom a `Calendar`, ktorý rozbalí: `TCalendarView` z Turbo Vision s kurzorom, ktorý
vyberá. Tlačidlo prečíta svoj riadok podľa `date_format`, otvorí sa na tom dni (alebo na dnešku) a vybraný deň zapíše
späť v tom istom zápise. [DateField](date-field.md) je popis, riadok a toto tlačidlo v jednom.

![Riadok s dátumom a rozbalený kalendár na marci 2026](../../en/widgets/shots/date-button.svg)

## V značkovaní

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

`link` menuje riadok, ktorý tlačidlo číta a vypĺňa. Alt+Down v riadku rozbalí kalendár, rovnako ako kliknutie na
tlačidlo.

## V Pythone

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

`button.open()` rozbalí kalendár z kódu; vráti `Calendar` alebo `None`, keď riadok nemôže prijať dátum.

## Calendar

Kalendár ukazuje mesiac: mesiac a rok medzi dvoma šípkami v hornom riadku, názvy dní v týždni, šesť týždňov a pod nimi
deň pod kurzorom zapísaný podľa `date_format` -- to, čo výber zapíše. Týždne začínajú pondelkom (`first_weekday` alebo
`CalendarView.default_first_weekday` pre všetky kalendáre). Kliknutie na mesiac alebo rok rozbalí ich zoznam.
`CalendarView` je tá istá mriežka bez rámu, pre vlastné okno.

| Vlastnosť `CalendarView` | Predvolená hodnota | Čo to je |
|---|---|---|
| `day` | `2000-01-01` | Deň pod kurzorom; ukázaný mesiac je jeho mesiac. |
| `first_weekday` | `0` | Deň v týždni prvého stĺpca: 0 je pondelok, 6 nedeľa. |
| `date_format` | `""` | Ako riadok pod týždňami zapisuje deň; ak je prázdny, taký riadok nie je. |
| `system` | `"gregorian"` | Kalendár, v ktorom je mriežka, kľúč z `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalendár, v ktorom riadok pod týždňami zapisuje deň. |
| `compact` | `False` | Iba týždne, ktoré mesiac má, so zapísaným riadkom hneď pod nimi. |

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `link` | `None` | Riadok, ktorý tlačidlo číta a vypĺňa. |
| `date_format` | `"%d-%m-%Y"` | Ako riadok zapisuje dátum, v direktívach `strftime`. |

## Klávesy

V riadku:

| Kláves | Čo robí |
|---|---|
| Alt+Down | Rozbalí kalendár |
| Up, Down | Posunie dátum o jednotku miesta pod textovým kurzorom |

V kalendári:

| Kláves | Čo robí |
|---|---|
| Left, Right, Up, Down | O deň, o týždeň |
| PgUp, PgDn | O mesiac |
| Ctrl+PgUp, Ctrl+PgDn | O rok |
| Home, End | Prvý a posledný deň mesiaca |
| T | Dnes |
| M, Y | Rozbalí zoznam mesiacov alebo rokov |
| Tab, Shift+Tab | Medzi dňami, mesiacom a rokom |
| Enter, Space | Vyberie deň: zapíše sa do riadku |
| Esc | Zavrie, riadok nechá tak, ako bol |

Kliknutie na deň ho vyberie; kliknutie na šípku alebo koliesko myši otočí mesiac.

## Pozri tiež

- [`DateButton` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
