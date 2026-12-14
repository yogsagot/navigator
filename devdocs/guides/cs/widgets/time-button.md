<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` vedle řádku s časem a `TimePicker`, který rozbaluje: malý ciferník s hodinami, minutami a sekundami vedle sebe
a šipkou nad a pod každou z nich. Tlačítko přečte svůj řádek podle `time_format`, otevře se na tom čase (nebo na
aktuálním) a vybraný čas zapíše zpět ve stejném zápisu. [TimeField](time-field.md) je popisek, řádek a toto tlačítko
v jednom.

![Řádek s časem s rozbaleným výběrem času na 09:30:00](../../en/widgets/shots/time-button.svg)

## Ve značkování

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

`link` jmenuje řádek, který tlačítko čte a plní. Alt+Down v řádku rozbalí výběr času, stejně jako kliknutí na
tlačítko.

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

`button.open()` rozbalí výběr času z kódu; vrátí `TimePicker`, nebo `None`, když řádek čas přijmout nemůže.

## TimePicker

| Vlastnost `TimePicker` | Výchozí | Co to je |
|---|---|---|
| `values` | `(0, 0, 0)` | Hodiny, minuty a sekundy, vždy ve 24hodinovém formátu. |
| `column` | `0` | Kterou z nich posouvají klávesy: 0, 1 nebo 2. |
| `seconds` | `True` | Zda se sekundy ukazují a posouvají. |
| `twelve` | `False` | Zda se hodina ukazuje od 1 do 12, se sloupcem `am`/`pm` na konci. |

Tlačítko nastaví `seconds` a `twelve` podle svého formátu: `%S` ukáže sekundy, `%p` sloupec `am`/`pm`.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `link` | `None` | Řádek, který tlačítko čte a plní. |
| `time_format` | `"%H:%M:%S"` | Jak řádek zapisuje čas, direktivami `strftime`. |

## Klávesy

V řádku:

| Klávesa | Co dělá |
|---|---|
| Alt+Down | Rozbalí výběr času |
| Up, Down | Posune čas o jednotku na místě pod textovým kurzorem |

Ve výběru času:

| Klávesa | Co dělá |
|---|---|
| Left, Right, Tab, Shift+Tab | Vybere hodiny, minuty nebo sekundy |
| Up, Down | Posune vybranou hodnotu o jedna, s přechodem dokola |
| PgUp, PgDn | Posune ji o deset |
| dvě číslice | Nastaví ji a přejde na další |
| N | Teď |
| A, P | Dopoledne nebo odpoledne, na 12hodinovém ciferníku |
| Enter | Vybere: čas přejde do řádku |
| Esc | Zavře a nechá řádek, jak byl |

Kliknutí na číslo je vybere, kliknutí na `▲` nebo `▼` je posune a kolečko myši nad číslem posouvá to číslo.

## Viz také

- [`TimeButton` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
