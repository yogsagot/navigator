<!-- source: 712ab3f62a2c -->
# HistoryList

Listen over linjer som er skrevet før, foldet ut over en inndatalinje av `▐↓▌`-knappen ved siden av den: Turbo Visions
`THistory` og `THistoryWindow`. Du plasserer knappen, en `History`; listen, en `HistoryList`, er det den åpner. Alle
knapper som navngir samme `history_id`, deler én liste, som tas vare på i databasen mellom øktene.

![En «Find»-dialogboks med historikken foldet ut over linjen, markøren på den andre oppføringen](../../en/widgets/shots/history-list.svg)

## I markering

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

Knappen kommer rett etter linjen sin og navngir linjen med `link`. Et [Field](field.md) er en tekst, en linje og denne
knappen i ett: `history_id: "find"` på et felt er alt som skal til.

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

`HISTORY` er lageret alle knappene bruker: `add(id, text)` legger en linje øverst (en liste beholder tjue, nyeste
først), `entries(id)` leser én tilbake, `remove` og `clear` glemmer. Listen i bildet ble foldet ut av
`History.open()`, slik Down i linjen gjør. Den lagret først linjens egen `on_key`, så listen åpnes på den andre
oppføringen, den før.

Ingenting mer trengs for å huske det som skrives: når dialogboksen godtas, lagres hver linje som har en historikk, og
når den avbrytes, lagres ingenting. Kall `button.record()` for å gjøre det selv.

### En fast liste i stedet

En knapp som får `choices`, folder ut disse i stedet for en historikk: en liste programmet gir den, for eksempel
brukerne en fil kan gis til. Den lagrer ingenting, åpnes på oppføringen linjen allerede holder, og det du skriver
søker i den.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Egenskaper

`History`, knappen:

| Egenskap | Standard | Hva den er |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md) der den husker og erstatter teksten. |
| `history_id` | `""` | Hvilken liste; alle knapper som navngir samme id, deler den. |
| `choices` | `[]` | En fast liste som foldes ut i stedet for historikken, når den ikke er tom. |

`store` er `HistoryStore` den leser, `HISTORY` med mindre et program gir den en annen. `HistoryList` den folder ut er
en [ListViewer](list-viewer.md) én kolonne bredere enn linjen på hver side og åtte rader høy, beskåret til
dialogboksen.

## Hendelser og taster

| Tast | Hva den gjør |
|---|---|
| Down i linjen, eller et klikk på `▐↓▌` | Lagrer linjen og folder ut listen |
| Enter, et dobbeltklikk | Setter oppføringen i linjen, hele markert, så det du skriver erstatter den |
| Esc | Lukker listen; linjen forblir som den var |
| Del | Glemmer oppføringen under markøren (bare i en historikk) |
| Skriving | Søker i en `choices`-liste: den første oppføringen som begynner slik |

## Se også

- [`History` og `HistoryList` i bibliotekreferansen](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Databasen](../12-database.md)
