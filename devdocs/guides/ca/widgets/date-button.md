<!-- source: 2d50aa797923 -->
# DateButton

El `▐↓▌` al costat d'una línia de data, i el `Calendar` que desplega: el `TCalendarView` de Turbo Vision amb un cursor
que tria. El botó llegeix la seva línia segons `date_format`, s'obre en aquell dia (o en el d'avui) i hi torna a
escriure el dia triat amb la mateixa grafia. Un [DateField](date-field.md) és un rètol, una línia i aquest botó en un
de sol.

![Una línia de data amb el calendari desplegat, al març del 2026](../../en/widgets/shots/date-button.svg)

## En marcatge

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

`link` anomena la línia que el botó llegeix i omple. Alt+Down a la línia desplega el calendari, com fa un clic sobre
el botó.

## En Python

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

`button.open()` desplega el calendari des del codi; retorna el `Calendar`, o `None` quan la línia no pot contenir una
data.

## El calendari

El calendari mostra un mes: el mes i l'any entre dues fletxes a la fila de dalt, els noms dels dies de la setmana, sis
setmanes i, a sota, el dia que hi ha sota el cursor escrit segons `date_format`: el que escriurà l'elecció. Les
setmanes comencen en dilluns (`first_weekday`, o `CalendarView.default_first_weekday` per a tots els calendaris). Un
clic sobre el mes o l'any en desplega una llista. `CalendarView` és la mateixa graella sense el marc, per a una
finestra pròpia.

| Propietat de `CalendarView` | Per defecte | Què és |
|---|---|---|
| `day` | `2000-01-01` | El dia sota el cursor; el mes que es mostra és el seu mes. |
| `first_weekday` | `0` | El dia de la setmana de la primera columna: 0 és dilluns, 6 és diumenge. |
| `date_format` | `""` | Com escriu el dia la fila de sota les setmanes; si és buit, no hi ha aquesta fila. |
| `system` | `"gregorian"` | El calendari en què és la graella, una clau de `navml.calendars.SYSTEMS`. |
| `label` | `""` | El calendari en què la fila de sota les setmanes escriu el dia. |
| `compact` | `False` | Només les setmanes que té el mes, amb la fila escrita just a sota. |

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `link` | `None` | La línia que el botó llegeix i omple. |
| `date_format` | `"%d-%m-%Y"` | Com escriu una data la línia, amb les directives de `strftime`. |

## Tecles

A la línia:

| Tecla | Què fa |
|---|---|
| Alt+Down | Desplega el calendari |
| Up, Down | Fa avançar o retrocedir la data en la posició que hi ha sota el cursor de text |

Al calendari:

| Tecla | Què fa |
|---|---|
| Left, Right, Up, Down | Un dia, una setmana |
| PgUp, PgDn | Un mes |
| Ctrl+PgUp, Ctrl+PgDn | Un any |
| Home, End | El primer i l'últim dia del mes |
| T | Avui |
| M, Y | Desplega la llista de mesos o d'anys |
| Tab, Shift+Tab | Entre els dies, el mes i l'any |
| Enter, Space | Tria el dia: va a la línia |
| Esc | Tanca, i deixa la línia com era |

Un clic sobre un dia el tria; un clic sobre una fletxa, o la roda del ratolí, canvia de mes.

## Vegeu també

- [`DateButton` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
