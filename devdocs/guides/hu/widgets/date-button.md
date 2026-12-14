<!-- source: 2d50aa797923 -->
# DateButton

A dátumsor melletti `▐↓▌`, és a `Calendar`, amelyet legördít: a Turbo Vision `TCalendarView`-ja egy választó
kurzorral. A gomb a `date_format` szerint olvassa a sorát, azon a napon nyílik meg (vagy a mai napon), és a
kiválasztott napot ugyanabban az írásmódban írja vissza. A [DateField](date-field.md) egy felirat, egy sor és ez a
gomb egyben.

![Egy dátumsor legördített naptárral, 2026 márciusánál](../../en/widgets/shots/date-button.svg)

## A jelölőnyelvben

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

A `link` nevezi meg a sort, amelyet a gomb olvas és kitölt. A sorban az Alt+Down legördíti a naptárt, ahogy a gombra
való kattintás is.

## Pythonban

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

A `button.open()` kódból gördíti le a naptárt; a `Calendar`-t adja vissza, vagy `None`-t, ha a sor nem tud dátumot
felvenni.

## A Calendar

A naptár egy hónapot mutat: a felső sorban két nyíl között a hónapot és az évet, a hét napjainak nevét, hat hetet,
alattuk pedig a kurzor alatti napot `date_format` szerint leírva -- azt, amit a választás beír. A hetek hétfővel
kezdődnek (`first_weekday`, vagy minden naptárra a `CalendarView.default_first_weekday`). A hónapra vagy az évre való
kattintás legördíti azok listáját. A `CalendarView` ugyanez a rács keret nélkül, saját ablakhoz.

| `CalendarView`-tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `day` | `2000-01-01` | A kurzor alatti nap; a mutatott hónap az ő hónapja. |
| `first_weekday` | `0` | Az első oszlop napja a héten: 0 a hétfő, 6 a vasárnap. |
| `date_format` | `""` | Hogyan írja le a napot a hetek alatti sor; üresen nincs ilyen sor. |
| `system` | `"gregorian"` | A naptár, amelyben a rács van, a `navml.calendars.SYSTEMS` egy kulcsa. |
| `label` | `""` | A naptár, amelyben a hetek alatti sor a napot leírja. |
| `compact` | `False` | Csak a hónap hetei, a leírt sor közvetlenül alattuk. |

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `link` | `None` | A sor, amelyet a gomb olvas és kitölt. |
| `date_format` | `"%d-%m-%Y"` | Hogyan írja le a sor a dátumot, a `strftime` direktíváival. |

## Billentyűk

A sorban:

| Billentyű | Mit csinál |
|---|---|
| Alt+Down | Legördíti a naptárt |
| Up, Down | A dátumot a beszúrási jel alatti helyiértékkel lépteti |

A naptárban:

| Billentyű | Mit csinál |
|---|---|
| Left, Right, Up, Down | Egy nap, egy hét |
| PgUp, PgDn | Egy hónap |
| Ctrl+PgUp, Ctrl+PgDn | Egy év |
| Home, End | A hónap első és utolsó napja |
| T | Ma |
| M, Y | Legördíti a hónapok vagy az évek listáját |
| Tab, Shift+Tab | A napok, a hónap és az év között |
| Enter, Space | Kiválasztja a napot: bekerül a sorba |
| Esc | Bezárja, a sort úgy hagyva, ahogy volt |

Egy napra kattintva kiválasztja azt; egy nyílra kattintva vagy a görgővel a hónapot lapozza.

## Lásd még

- [`DateButton` a könyvtári referenciában](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
