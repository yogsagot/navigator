<!-- source: 712ab3f62a2c -->
# HistoryList

Listi línanna sem áður voru slegnar inn, felldur niður yfir innsláttarlínu af hnappinum `▐↓▌` við hlið hennar: `THistory` og `THistoryWindow` úr Turbo Vision. Þú setur hnappinn, `History`; listinn, `HistoryList`, er það sem hann opnar. Allir hnappar sem nefna sama `history_id` deila einum lista, sem geymdur er í gagnagrunninum á milli lota.

![Svargluggi „Find“ með ferilinn felldan niður yfir línuna, bendillinn á annarri færslu](../../en/widgets/shots/history-list.svg)

## Í ívafi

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

Hnappurinn kemur beint á eftir línu sinni og nefnir línuna með `link`. [Field](field.md) er yfirskrift, lína og þessi hnappur í einu: `history_id: "find"` á reit er allt sem þarf.

## Í Python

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

`HISTORY` er geymslan sem allir hnappar nota: `add(id, text)` setur línu efst (listi heldur tuttugu, nýjasta fyrst), `entries(id)` les einn til baka, `remove` og `clear` gleyma. Listinn á myndinni var felldur niður af `History.open()`, eins og Down í línunni gerir. Hann skráði fyrst eigið `on_key` línunnar, svo að listinn opnast á annarri færslunni, þeirri sem kom á undan.

Ekkert meira þarf að gera til að muna það sem slegið er inn: þegar svarglugginn er samþykktur er hver lína með feril skráð, og sé hætt við hann er ekkert skráð. Kallaðu á `button.record()` til að gera það sjálfur.

### Fastur listi í staðinn

Hnappur sem fær `choices` fellir þá niður í stað ferils: lista sem forritið réttir fram, svo sem notendurna sem gefa má skrá. Hann skráir ekkert, opnast á færslunni sem línan geymir þegar, og innsláttur leitar í honum.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Eiginleikar

`History`, hnappurinn:

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md) sem hann man textann úr og skiptir út. |
| `history_id` | `""` | Hvaða listi; allir hnappar sem nefna sama auðkenni deila honum. |
| `choices` | `[]` | Fastur listi til að fella niður í stað ferilsins, þegar hann er ekki tómur. |

`store` er `HistoryStore` sem hann les, `HISTORY` nema forrit rétti fram aðra. `HistoryList` sem hann fellir niður er [ListViewer](list-viewer.md) einum dálki breiðari en línan hvorum megin og átta línur á hæð, skorinn við svargluggann.

## Atburðir og lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Down í línunni, eða smellur á `▐↓▌` | Skrá línuna og fella niður listann |
| Enter, tvísmellur | Setja færsluna í línuna, alla valda, svo að innsláttur kemur í hennar stað |
| Esc | Loka listanum; línan helst eins og hún var |
| Del | Gleyma færslunni undir bendlinum (aðeins í ferli) |
| Innsláttur | Leita í `choices`-lista: fyrsta færslan sem byrjar þannig |

## Sjá einnig

- [`History` og `HistoryList` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Gagnagrunnurinn](../12-database.md)
