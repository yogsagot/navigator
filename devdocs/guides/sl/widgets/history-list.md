<!-- source: 712ab3f62a2c -->
# HistoryList

Seznam prej vnesenih vrstic, ki ga gumb `▐↓▌` ob vnosni vrstici spusti čeznjo: `THistory` in `THistoryWindow` iz
Turbo Visiona. Postavite gumb, `History`; seznam, `HistoryList`, je tisto, kar gumb odpre. Vsi gumbi, ki navajajo isti
`history_id`, si delijo en seznam, ki se med sejami hrani v podatkovni zbirki.

![Pogovorno okno „Find“ z zgodovino, spuščeno čez vrstico, kazalec je na drugem vnosu](../../en/widgets/shots/history-list.svg)

## V oznakah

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

Gumb pride takoj za svojo vrstico in jo poimenuje z `link`. [Field](field.md) je napis, vrstica in ta gumb v enem:
`history_id: "find"` na polju je vse, kar je treba.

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

`HISTORY` je shramba, ki jo uporablja vsak gumb: `add(id, text)` postavi vrstico na vrh (seznam jih hrani dvajset,
najnovejše prve), `entries(id)` enega prebere nazaj, `remove` in `clear` pozabita. Seznam na sliki je spustil
`History.open()`, kot to stori Down v vrstici. Najprej je zapisal vrstico, kot to stori lastni `on_key` vrstice, zato
se seznam odpre na drugem vnosu, tistem pred njo.

Da si zapomnite, kar je vtipkano, ni treba storiti ničesar več: potrditev pogovornega okna zapiše vsako vrstico z
zgodovino, preklic pa ne zapiše ničesar. Če želite to storiti sami, pokličite `button.record()`.

### Namesto tega stalen seznam

Gumb, ki dobi `choices`, spusti te namesto zgodovine: seznam, ki ga preda program, na primer uporabnike, ki jim je
mogoče dati datoteko. Ne zapiše ničesar, odpre se na vnosu, ki ga vrstica že vsebuje, tipkanje pa v njem išče.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Lastnosti

`History`, gumb:

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), katere besedilo si zapomni in ga zamenja. |
| `history_id` | `""` | Kateri seznam; vsi gumbi, ki navajajo isti id, si ga delijo. |
| `choices` | `[]` | Stalen seznam, ki se spusti namesto zgodovine, kadar ni prazen. |

`store` je `HistoryStore`, ki ga bere, `HISTORY`, razen če program preda drugega. `HistoryList`, ki ga spusti, je
[ListViewer](list-viewer.md), na vsaki strani za en stolpec širši od vrstice in visok osem vrstic, obrezan na
pogovorno okno.

## Dogodki in tipke

| Tipka | Kaj naredi |
|---|---|
| Down v vrstici ali klik na `▐↓▌` | Zapiše vrstico in spusti seznam |
| Enter, dvoklik | Postavi vnos v vrstico, ves izbran, tako da ga tipkanje zamenja |
| Esc | Zapre seznam; vrstica ostane, kakršna je bila |
| Del | Pozabi vnos pod kazalcem (samo v zgodovini) |
| Tipkanje | Išče po seznamu `choices`: prvi vnos, ki se tako začne |

## Glejte tudi

- [`History` in `HistoryList` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Podatkovna zbirka](../12-database.md)
