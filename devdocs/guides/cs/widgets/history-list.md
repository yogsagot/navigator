<!-- source: 712ab3f62a2c -->
# HistoryList

Seznam dříve napsaných řádků, který nad vstupním řádkem rozbalí tlačítko `▐↓▌` vedle něj: `THistory` a
`THistoryWindow` z Turbo Vision. Umístíte tlačítko, `History`; seznam, `HistoryList`, je to, co otevírá. Všechna
tlačítka se stejným `history_id` sdílejí jeden seznam, uchovávaný v databázi mezi sezeními.

![Dialogové okno „Find“ s historií rozbalenou nad řádkem, kurzor na druhé položce](../../en/widgets/shots/history-list.svg)

## Ve značkování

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

Tlačítko patří hned za svůj řádek a pojmenovává ho vlastností `link`. [Field](field.md) je popisek, řádek a toto
tlačítko v jednom: `history_id: "find"` na poli je vše, co je potřeba.

## V Pythonu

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

`HISTORY` je úložiště, které používají všechna tlačítka: `add(id, text)` dá řádek navrch (seznam jich drží dvacet,
nejnovější první), `entries(id)` jeden přečte zpět, `remove` a `clear` zapomínají. Seznam na obrázku rozbalila
`History.open()`, stejně jako Down v řádku. Nejprve zaznamenala vlastní `on_key` řádku, takže se seznam otevře na
druhé položce, té předchozí.

Aby se pamatovalo, co bylo napsáno, není třeba dělat nic dalšího: potvrzení dialogového okna zaznamená každý řádek
s historií a zrušení nezaznamená nic. Chcete-li to udělat sami, zavolejte `button.record()`.

### Místo toho pevný seznam

Tlačítko, které dostane `choices`, rozbalí místo historie je: seznam, který předá program, třeba uživatele, kterým
lze soubor přidělit. Nic nezaznamenává, otevře se na položce, kterou už řádek obsahuje, a psaní v něm vyhledává.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Vlastnosti

`History`, tlačítko:

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), jehož text si pamatuje a nahrazuje. |
| `history_id` | `""` | Který seznam; sdílí ho všechna tlačítka se stejným id. |
| `choices` | `[]` | Pevný seznam, který se rozbalí místo historie, když není prázdný. |

`store` je `HistoryStore`, ze kterého čte, `HISTORY`, pokud program nepředá jiné. `HistoryList`, který rozbalí, je
[ListViewer](list-viewer.md) o sloupec širší než řádek na každé straně a osm řádků vysoký, oříznutý na dialogové okno.

## Události a klávesy

| Klávesa | Co dělá |
|---|---|
| Down v řádku, nebo kliknutí na `▐↓▌` | Zaznamená řádek a rozbalí seznam |
| Enter, dvojklik | Vloží položku do řádku, celou vybranou, takže psaní ji nahradí |
| Esc | Zavře seznam; řádek zůstane, jak byl |
| Del | Zapomene položku pod kurzorem (jen u historie) |
| Psaní | Vyhledává v seznamu `choices`: první položka, která tak začíná |

## Viz také

- [`History` a `HistoryList` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Databáze](../12-database.md)
