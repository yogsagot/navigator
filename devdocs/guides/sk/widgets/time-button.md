<!-- source: 5f9aca1879be -->
# TimeButton

Tlačidlo `▐↓▌` vedľa riadku s časom a `TimePicker`, ktorý rozbalí: malý ciferník s hodinami, minútami a sekundami
vedľa seba a šípkou nad a pod každou z nich. Tlačidlo prečíta svoj riadok podľa `time_format`, otvorí sa na tom čase
(alebo na aktuálnom) a vybraný čas zapíše späť v tom istom zápise. [TimeField](time-field.md) je popis, riadok a toto
tlačidlo v jednom.

![Riadok s časom a rozbalený výber času na 09:30:00](../../en/widgets/shots/time-button.svg)

## V značkovaní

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

`link` menuje riadok, ktorý tlačidlo číta a vypĺňa. Alt+Down v riadku rozbalí výber času, rovnako ako kliknutie na
tlačidlo.

## V Pythone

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

`button.open()` rozbalí výber času z kódu; vráti `TimePicker` alebo `None`, keď riadok nemôže prijať čas.

## TimePicker

| Vlastnosť `TimePicker` | Predvolená hodnota | Čo to je |
|---|---|---|
| `values` | `(0, 0, 0)` | Hodiny, minúty a sekundy, vždy v 24-hodinovom formáte. |
| `column` | `0` | Ktorú z nich posúvajú klávesy: 0, 1 alebo 2. |
| `seconds` | `True` | Či sa sekundy ukazujú a posúvajú. |
| `twelve` | `False` | Či sa hodina ukazuje od 1 do 12 so stĺpcom `am`/`pm` na konci. |

Tlačidlo nastaví `seconds` a `twelve` podľa svojho formátu: `%S` ukáže sekundy, `%p` stĺpec `am`/`pm`.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `link` | `None` | Riadok, ktorý tlačidlo číta a vypĺňa. |
| `time_format` | `"%H:%M:%S"` | Ako riadok zapisuje čas, v direktívach `strftime`. |

## Klávesy

V riadku:

| Kláves | Čo robí |
|---|---|
| Alt+Down | Rozbalí výber času |
| Up, Down | Posunie čas o jednotku miesta pod textovým kurzorom |

Vo výbere času:

| Kláves | Čo robí |
|---|---|
| Left, Right, Tab, Shift+Tab | Vyberie hodiny, minúty alebo sekundy |
| Up, Down | Posunie vybranú časť o jedna, dookola |
| PgUp, PgDn | Posunie ju o desať |
| dve číslice | Nastavia ju a prejde sa na ďalšiu |
| N | Teraz |
| A, P | Dopoludnia alebo popoludní, na 12-hodinovom ciferníku |
| Enter | Vyberie: čas sa zapíše do riadku |
| Esc | Zavrie, riadok nechá tak, ako bol |

Kliknutie na číslo ho vyberie, kliknutie na `▲` alebo `▼` ho posunie a koliesko myši nad číslom posúva to číslo.

## Pozri tiež

- [`TimeButton` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
