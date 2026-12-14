<!-- source: 712ab3f62a2c -->
# HistoryList

De lijst van eerder getypte regels, over een invoerregel opengeklapt door de knop `▐↓▌` ernaast: de `THistory` en
`THistoryWindow` van Turbo Vision. U plaatst de knop, een `History`; de lijst, een `HistoryList`, is wat die opent.
Alle knoppen die dezelfde `history_id` noemen delen één lijst, die tussen sessies in de database bewaard wordt.

![Een dialoogvenster "Find" met zijn geschiedenis over de regel opengeklapt, de cursor op het tweede item](../../en/widgets/shots/history-list.svg)

## In opmaak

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

De knop komt direct na zijn regel en noemt de regel via `link`. Een [Field](field.md) is een opschrift, een regel en
deze knop in één: `history_id: "find"` op een veld is alles wat nodig is.

## In Python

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

`HISTORY` is de opslag die elke knop gebruikt: `add(id, text)` zet een regel bovenaan (een lijst bewaart er twintig,
de nieuwste eerst), `entries(id)` leest er een terug, `remove` en `clear` vergeten. De lijst in de afbeelding is
opengeklapt door `History.open()`, zoals Down in de regel doet. Die legde eerst de eigen `on_key` van de regel vast,
dus de lijst opent op het tweede item, het vorige.

Er hoeft verder niets te gebeuren om te onthouden wat getypt wordt: het dialoogvenster accepteren legt elke regel met
een geschiedenis vast, en het annuleren legt niets vast. Roep `button.record()` aan om het zelf te doen.

### In plaats daarvan een vaste lijst

Een knop die `choices` krijgt, klapt die open in plaats van een geschiedenis: een lijst die het programma aanreikt,
zoals de gebruikers aan wie een bestand gegeven kan worden. Hij legt niets vast, opent op het item dat de regel al
bevat, en typen doorzoekt hem.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Eigenschappen

`History`, de knop:

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `link` | `None` | De [InputLine](input-line.md) waarvan hij de tekst onthoudt en vervangt. |
| `history_id` | `""` | Welke lijst; elke knop die hetzelfde id noemt, deelt hem. |
| `choices` | `[]` | Een vaste lijst om open te klappen in plaats van de geschiedenis, als hij niet leeg is. |

`store` is de `HistoryStore` die hij leest, `HISTORY` tenzij een programma een andere aanreikt. De `HistoryList` die
hij openklapt is een [ListViewer](list-viewer.md), aan elke kant één kolom breder dan de regel en acht rijen hoog,
bijgesneden tot het dialoogvenster.

## Events en toetsen

| Toets | Wat het doet |
|---|---|
| Down in de regel, of een klik op `▐↓▌` | Legt de regel vast en klapt de lijst open |
| Enter, een dubbelklik | Zet het item in de regel, helemaal geselecteerd, zodat typen het vervangt |
| Esc | Sluit de lijst; de regel blijft zoals hij was |
| Del | Vergeet het item onder de cursor (alleen bij een geschiedenis) |
| Typen | Doorzoekt een `choices`-lijst: het eerste item dat zo begint |

## Zie ook

- [`History` en `HistoryList` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [De database](../12-database.md)
