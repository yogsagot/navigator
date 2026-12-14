<!-- source: 2d50aa797923 -->
# DateButton

Przycisk `▐↓▌` obok wiersza daty i rozwijany przez niego `Calendar`: `TCalendarView` z Turbo Vision z kursorem, który
wybiera. Przycisk odczytuje swój wiersz według `date_format`, otwiera się na tym dniu (albo na dzisiejszym) i zapisuje
wybrany dzień z powrotem w tej samej pisowni. [DateField](date-field.md) to podpis, wiersz i ten przycisk w jednym.

![Wiersz daty z rozwiniętym kalendarzem, na marcu 2026](../../en/widgets/shots/date-button.svg)

## W znacznikach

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

`link` wskazuje wiersz, który przycisk odczytuje i wypełnia. Alt+Down w wierszu rozwija kalendarz, tak jak kliknięcie
przycisku.

## W Pythonie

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

`button.open()` rozwija kalendarz z kodu; zwraca `Calendar` albo `None`, gdy wiersz nie może przyjąć daty.

## Calendar

Kalendarz pokazuje miesiąc: w górnym wierszu miesiąc i rok między dwiema strzałkami, nazwy dni tygodnia, sześć
tygodni, a pod nimi dzień pod kursorem zapisany według `date_format` -- to, co zapisze wybór. Tygodnie zaczynają się od
poniedziałku (`first_weekday` albo `CalendarView.default_first_weekday` dla każdego kalendarza). Kliknięcie miesiąca
lub roku rozwija ich listę. `CalendarView` to ta sama siatka bez ramki, do osobnego okna.

| Właściwość `CalendarView` | Domyślnie | Co to jest |
|---|---|---|
| `day` | `2000-01-01` | Dzień pod kursorem; pokazywany miesiąc to jego miesiąc. |
| `first_weekday` | `0` | Dzień tygodnia pierwszej kolumny: 0 to poniedziałek, 6 to niedziela. |
| `date_format` | `""` | Jak wiersz pod tygodniami zapisuje dzień; pusty -- takiego wiersza nie ma. |
| `system` | `"gregorian"` | Kalendarz, w którym jest siatka, klucz z `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalendarz, w którym wiersz pod tygodniami zapisuje dzień. |
| `compact` | `False` | Tylko tygodnie, które ma miesiąc, z zapisanym dniem tuż pod nimi. |

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `link` | `None` | Wiersz, który przycisk odczytuje i wypełnia. |
| `date_format` | `"%d-%m-%Y"` | Jak wiersz zapisuje datę, w dyrektywach `strftime`. |

## Klawisze

W wierszu:

| Klawisz | Co robi |
|---|---|
| Alt+Down | Rozwija kalendarz |
| Up, Down | Zmienia datę o pozycję pod karetką |

W kalendarzu:

| Klawisz | Co robi |
|---|---|
| Left, Right, Up, Down | Dzień, tydzień |
| PgUp, PgDn | Miesiąc |
| Ctrl+PgUp, Ctrl+PgDn | Rok |
| Home, End | Pierwszy i ostatni dzień miesiąca |
| T | Dzisiaj |
| M, Y | Rozwija listę miesięcy lub lat |
| Tab, Shift+Tab | Między dniami, miesiącem i rokiem |
| Enter, Space | Wybiera dzień: trafia on do wiersza |
| Esc | Zamyka, zostawiając wiersz bez zmian |

Kliknięcie dnia go wybiera; kliknięcie strzałki albo kółko myszy zmienia miesiąc.

## Zobacz też

- [`DateButton` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
