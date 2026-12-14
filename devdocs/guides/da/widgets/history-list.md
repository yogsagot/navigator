<!-- source: 712ab3f62a2c -->
# HistoryList

Listen over tidligere indtastede linjer, foldet ud over en inputlinje af knappen `▐↓▌` ved siden af den: Turbo
Visions `THistory` og `THistoryWindow`. Du placerer knappen, en `History`; listen, en `HistoryList`, er det, den
åbner. Alle knapper, der angiver samme `history_id`, deler én liste, som gemmes i databasen mellem sessionerne.

![En "Find"-dialogboks med sin historik foldet ud over linjen, markøren på den anden post](../../en/widgets/shots/history-list.svg)

## I markup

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

Knappen står lige efter sin linje og navngiver linjen med `link`. Et [Field](field.md) er en tekst, en linje og
denne knap i ét: `history_id: "find"` på et felt er alt, der skal til.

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

`HISTORY` er det lager, alle knapper bruger: `add(id, text)` lægger en linje øverst (en liste beholder tyve, nyeste
først), `entries(id)` læser én tilbage, `remove` og `clear` glemmer. Billedets liste blev foldet ud af
`History.open()`, som Down i linjen gør. Den gemte først linjens egen `on_key`, så listen åbner på den anden post,
den forrige.

Der skal ikke gøres mere for at huske det indtastede: når dialogboksen accepteres, gemmes hver linje med en
historik, og når den annulleres, gemmes intet. Kald `button.record()` for at gøre det selv.

### En fast liste i stedet

En knap, der får `choices`, folder dem ud i stedet for en historik: en liste, som programmet giver den, som de
brugere, en fil kan gives til. Den gemmer intet, åbner på den post, linjen allerede indeholder, og den søges ved at
skrive.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Egenskaber

`History`, knappen:

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `link` | `None` | Den [InputLine](input-line.md), hvis tekst den husker og erstatter. |
| `history_id` | `""` | Hvilken liste; alle knapper, der angiver samme id, deler den. |
| `choices` | `[]` | En fast liste at folde ud i stedet for historikken, når den ikke er tom. |

`store` er den `HistoryStore`, den læser, `HISTORY`, medmindre et program giver den en anden. Den `HistoryList`, den
folder ud, er en [ListViewer](list-viewer.md), der er én kolonne bredere end linjen på hver side og otte rækker høj,
beskåret til dialogboksen.

## Hændelser og taster

| Tast | Hvad den gør |
|---|---|
| Down i linjen, eller et klik på `▐↓▌` | Gem linjen og fold listen ud |
| Enter, et dobbeltklik | Sæt posten i linjen, markeret helt, så det, der skrives, erstatter den |
| Esc | Luk listen; linjen bliver, som den var |
| Del | Glem posten under markøren (kun en historik) |
| At skrive | Søg i en `choices`-liste: den første post, der begynder sådan |

## Se også

- [`History` og `HistoryList` i biblioteksreferencen](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Databasen](../12-database.md)
