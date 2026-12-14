<!-- source: 5f9aca1879be -->
# TimeButton

Az idősor melletti `▐↓▌`, és a `TimePicker`, amelyet legördít: kis óralap, egymás mellett az órákkal, percekkel és
másodpercekkel, mindegyik fölött és alatt egy nyíllal. A gomb a `time_format` szerint olvassa a sorát, azon az
időponton nyílik meg (vagy a mostanin), és a választott időt ugyanabban az írásmódban írja vissza. A
[TimeField](time-field.md) egy felirat, egy sor és ez a gomb egyben.

![Egy idősor legördített időválasztóval, 09:30:00-nál](../../en/widgets/shots/time-button.svg)

## A jelölőnyelvben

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

A `link` nevezi meg a sort, amelyet a gomb olvas és kitölt. A sorban az Alt+Down legördíti a választót, ahogy a
gombra való kattintás is.

## Pythonban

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

A `button.open()` kódból gördíti le a választót; a `TimePicker`-t adja vissza, vagy `None`-t, ha a sor nem tud
időpontot felvenni.

## A TimePicker

| `TimePicker`-tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `values` | `(0, 0, 0)` | Az órák, percek és másodpercek, mindig 24 órás formában. |
| `column` | `0` | Melyiküket léptetik a billentyűk: 0, 1 vagy 2. |
| `seconds` | `True` | Látszanak-e és léptethetők-e a másodpercek. |
| `twelve` | `False` | Az óra 1-től 12-ig látszik-e, utolsóként egy `am`/`pm` oszloppal. |

A gomb a formátumából állítja be a `seconds`-ot és a `twelve`-et: a `%S` mutatja a másodperceket, a `%p` az
`am`/`pm` oszlopot.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `link` | `None` | A sor, amelyet a gomb olvas és kitölt. |
| `time_format` | `"%H:%M:%S"` | Hogyan írja le a sor az időt, a `strftime` direktíváival. |

## Billentyűk

A sorban:

| Billentyű | Mit csinál |
|---|---|
| Alt+Down | Legördíti a választót |
| Up, Down | Az időt a beszúrási jel alatti helyiértékkel lépteti |

A választóban:

| Billentyű | Mit csinál |
|---|---|
| Left, Right, Tab, Shift+Tab | Kiválasztja az órákat, perceket vagy másodperceket |
| Up, Down | A kiválasztottat eggyel lépteti, körbefordulva |
| PgUp, PgDn | Tízzel lépteti |
| két számjegy | Beállítja, és továbblép a következőre |
| N | Most |
| A, P | Délelőtt vagy délután, 12 órás óralapon |
| Enter | Kiválasztja: az idő bekerül a sorba |
| Esc | Bezárja, a sort úgy hagyva, ahogy volt |

Egy számra kattintva kiválasztja azt, a `▲`-ra vagy a `▼`-re kattintva lépteti, a görgő pedig egy szám fölött azt
lépteti.

## Lásd még

- [`TimeButton` a könyvtári referenciában](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
