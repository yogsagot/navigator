<!-- source: 712ab3f62a2c -->
# HistoryList

Zoznam riadkov zadaných predtým, ktorý nad vstupným riadkom rozbalí tlačidlo `▐↓▌` vedľa neho: `THistory` a
`THistoryWindow` z Turbo Vision. Vy umiestnite tlačidlo, `History`; zoznam, `HistoryList`, je to, čo otvorí. Všetky
tlačidlá s rovnakým `history_id` zdieľajú jeden zoznam, uchovávaný v databáze medzi reláciami.

![Dialógové okno „Find“ s históriou rozbalenou nad riadkom, kurzor na druhej položke](../../en/widgets/shots/history-list.svg)

## V značkovaní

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

Tlačidlo ide hneď za svoj riadok a pomenúva ho pomocou `link`. [Field](field.md) je popis, riadok a toto tlačidlo
v jednom: na poli stačí `history_id: "find"`.

## V Pythone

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

`HISTORY` je úložisko, ktoré používa každé tlačidlo: `add(id, text)` vloží riadok navrch (zoznam si drží dvadsať,
najnovšie prvé), `entries(id)` jeden prečíta späť, `remove` a `clear` zabúdajú. Zoznam na obrázku rozbalilo
`History.open()`, ako to robí Down v riadku. Najprv zaznamenalo vlastné `on_key` riadka, takže sa zoznam otvorí na
druhej položke, tej predchádzajúcej.

Na zapamätanie toho, čo bolo napísané, netreba robiť nič ďalšie: potvrdenie dialógového okna zaznamená každý riadok
s históriou a jeho zrušenie nezaznamená nič. Ak to chcete urobiť sami, zavolajte `button.record()`.

### Namiesto toho pevný zoznam

Tlačidlo, ktoré dostane `choices`, rozbalí tie namiesto histórie: zoznam, ktorý odovzdá program, napríklad
používateľov, ktorým možno súbor priradiť. Nič nezaznamenáva, otvorí sa na položke, ktorú riadok už obsahuje, a
písaním sa v ňom vyhľadáva.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Vlastnosti

`History`, tlačidlo:

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), ktorého text si pamätá a nahrádza. |
| `history_id` | `""` | Ktorý zoznam; všetky tlačidlá s rovnakým id ho zdieľajú. |
| `choices` | `[]` | Pevný zoznam, ktorý sa rozbalí namiesto histórie, ak nie je prázdny. |

`store` je `HistoryStore`, ktorý číta, `HISTORY`, ak program neodovzdá iný. `HistoryList`, ktorý rozbalí, je
[ListViewer](list-viewer.md) o jeden stĺpec širší ako riadok na každej strane a vysoký osem riadkov, orezaný na
dialógové okno.

## Udalosti a klávesy

| Kláves | Čo robí |
|---|---|
| Down v riadku alebo kliknutie na `▐↓▌` | Zaznamená riadok a rozbalí zoznam |
| Enter, dvojité kliknutie | Vloží položku do riadka, celú vybranú, takže písanie ju nahradí |
| Esc | Zatvorí zoznam; riadok zostane, ako bol |
| Del | Zabudne položku pod kurzorom (len v histórii) |
| Písanie | Vyhľadáva v zozname `choices`: prvá položka, ktorá tak začína |

## Pozri tiež

- [`History` a `HistoryList` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Databáza](../12-database.md)
