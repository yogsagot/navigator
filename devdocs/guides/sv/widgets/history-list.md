<!-- source: 712ab3f62a2c -->
# HistoryList

Listan över rader som skrivits tidigare, utfälld över en inmatningsrad av knappen `▐↓▌` bredvid den: Turbo Visions
`THistory` och `THistoryWindow`. Du placerar knappen, en `History`; listan, en `HistoryList`, är det den öppnar. Alla
knappar som anger samma `history_id` delar en lista, som sparas i databasen mellan sessionerna.

![En dialogruta ”Find” med sin historik utfälld över raden, markören på den andra posten](../../en/widgets/shots/history-list.svg)

## I märkspråket

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Knappen kommer direkt efter sin rad och namnger raden med `link`. Ett [Field](field.md) är en rubrik, en rad och den
här knappen i ett: `history_id: "find"` på ett fält är allt som behövs.

## I Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` är lagret som alla knappar använder: `add(id, text)` lägger en rad överst (en lista behåller tjugo, nyaste
först), `entries(id)` läser tillbaka en, `remove` och `clear` glömmer. Listan i bilden fälldes ut av
`History.open()`, som Down i raden gör. Den sparade först radens egen `on_key`, så listan öppnas på den andra posten,
den föregående.

Inget mer behöver göras för att komma ihåg det som skrivs: att godkänna dialogrutan sparar varje rad som har en
historik, och att avbryta den sparar ingenting. Anropa `button.record()` för att göra det själv.

### En fast lista i stället

En knapp som får `choices` fäller ut dem i stället för en historik: en lista som programmet lämnar in, till exempel
de användare som en fil kan ges till. Den sparar ingenting, öppnas på den post som raden redan håller, och det du
skriver söker i den.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Egenskaper

`History`, knappen:

| Egenskap | Standard | Vad det är |
|---|---|---|
| `link` | `None` | Den [InputLine](input-line.md) vars text den kommer ihåg och ersätter. |
| `history_id` | `""` | Vilken lista; alla knappar som anger samma id delar den. |
| `choices` | `[]` | En fast lista att fälla ut i stället för historiken, när den inte är tom. |

`store` är det `HistoryStore` den läser, `HISTORY` om inte ett program lämnar in ett annat. Den `HistoryList` den
fäller ut är en [ListViewer](list-viewer.md) som är en kolumn bredare än raden på var sida och åtta rader hög,
beskuren till dialogrutan.

## Händelser och tangenter

| Tangent | Vad den gör |
|---|---|
| Down i raden, eller ett klick på `▐↓▌` | Spara raden och fäll ut listan |
| Enter, ett dubbelklick | Lägg posten i raden, helt markerad, så att det du skriver ersätter den |
| Esc | Stäng listan; raden förblir som den var |
| Del | Glöm posten under markören (bara i en historik) |
| Skriva | Sök i en `choices`-lista: den första posten som börjar så |

## Se även

- [`History` och `HistoryList` i biblioteksreferensen](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Databasen](../12-database.md)
