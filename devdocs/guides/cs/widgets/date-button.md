<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` vedle řádku s datem a `Calendar`, který rozbaluje: `TCalendarView` z Turbo Vision s kurzorem, kterým se
vybírá. Tlačítko přečte svůj řádek podle `date_format`, otevře se na tom dni (nebo na dnešku) a vybraný den zapíše
zpět ve stejném zápisu. [DateField](date-field.md) je popisek, řádek a toto tlačítko v jednom.

![Řádek s datem s rozbaleným kalendářem na březnu 2026](../../en/widgets/shots/date-button.svg)

## Ve značkování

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

`link` jmenuje řádek, který tlačítko čte a plní. Alt+Down v řádku rozbalí kalendář, stejně jako kliknutí na
tlačítko.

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

`button.open()` rozbalí kalendář z kódu; vrátí `Calendar`, nebo `None`, když řádek datum přijmout nemůže.

## Calendar

Kalendář ukazuje měsíc: měsíc a rok mezi dvěma šipkami v horním řádku, jména dnů v týdnu, šest týdnů a pod nimi den
pod kurzorem zapsaný podle `date_format` -- to, co výběr zapíše. Týdny začínají pondělím (`first_weekday`, nebo
`CalendarView.default_first_weekday` pro všechny kalendáře). Kliknutí na měsíc nebo rok rozbalí jejich seznam.
`CalendarView` je stejná mřížka bez rámečku, pro vlastní okno.

| Vlastnost `CalendarView` | Výchozí | Co to je |
|---|---|---|
| `day` | `2000-01-01` | Den pod kurzorem; zobrazený měsíc je jeho měsíc. |
| `first_weekday` | `0` | Den v týdnu prvního sloupce: 0 je pondělí, 6 neděle. |
| `date_format` | `""` | Jak řádek pod týdny zapisuje den; prázdné znamená žádný takový řádek. |
| `system` | `"gregorian"` | Kalendář, v němž je mřížka, klíč z `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalendář, v němž řádek pod týdny zapisuje den. |
| `compact` | `False` | Jen týdny, které měsíc má, se zapsaným řádkem hned pod nimi. |

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `link` | `None` | Řádek, který tlačítko čte a plní. |
| `date_format` | `"%d-%m-%Y"` | Jak řádek zapisuje datum, direktivami `strftime`. |

## Klávesy

V řádku:

| Klávesa | Co dělá |
|---|---|
| Alt+Down | Rozbalí kalendář |
| Up, Down | Posune datum o jednotku na místě pod textovým kurzorem |

V kalendáři:

| Klávesa | Co dělá |
|---|---|
| Left, Right, Up, Down | O den, o týden |
| PgUp, PgDn | O měsíc |
| Ctrl+PgUp, Ctrl+PgDn | O rok |
| Home, End | První a poslední den měsíce |
| T | Dnešek |
| M, Y | Rozbalí seznam měsíců nebo let |
| Tab, Shift+Tab | Mezi dny, měsícem a rokem |
| Enter, Space | Vybere den: přejde do řádku |
| Esc | Zavře a nechá řádek, jak byl |

Kliknutí na den jej vybere; kliknutí na šipku nebo kolečko myši otočí měsíc.

## Viz také

- [`DateButton` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
