<!-- source: 712ab3f62a2c -->
# HistoryList

Popis prethodno upisanih redaka, koji gumb `▐↓▌` pokraj retka za unos otvara preko njega: Turbo Visionovi `THistory` i `THistoryWindow`. Vi smještate gumb, `History`; popis, `HistoryList`, ono je što on otvara. Svi gumbi koji imenuju isti `history_id` dijele jedan popis, koji se čuva u bazi podataka između sesija.

![Dijaloški okvir „Find“ s poviješću otvorenom preko retka, pokazivač na drugoj stavci](../../en/widgets/shots/history-list.svg)

## U označavanju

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

Gumb dolazi odmah nakon svojega retka i imenuje ga svojstvom `link`. [Field](field.md) je natpis, redak i ovaj gumb u jednom: `history_id: "find"` na polju je sve što treba.

## U Pythonu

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

`HISTORY` je spremište koje koristi svaki gumb: `add(id, text)` stavlja redak na vrh (popis čuva dvadeset, najnoviji prvi), `entries(id)` čita jedan natrag, a `remove` i `clear` zaboravljaju. Popis na slici otvorio je `History.open()`, kao što to čini Down u retku. On je najprije zabilježio vlastiti redak `on_key`, pa se popis otvara na drugoj stavci, onoj prethodnoj.

Za pamćenje upisanoga ne treba ništa više učiniti: prihvaćanje dijaloškog okvira bilježi svaki redak s poviješću, a odustajanje ne bilježi ništa. Pozovite `button.record()` da to učinite sami.

### Umjesto toga stalan popis

Gumb kojem je zadan `choices` otvara njih umjesto povijesti: popis koji predaje program, poput korisnika kojima se datoteka može dati. Ništa ne bilježi, otvara se na stavci koju redak već sadrži, a tipkanjem se u njemu pretražuje.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Svojstva

`History`, gumb:

| Svojstvo | Zadano | Što je |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md) čiji tekst pamti i zamjenjuje. |
| `history_id` | `""` | Koji popis; svi gumbi koji imenuju isti id dijele ga. |
| `choices` | `[]` | Stalan popis koji se otvara umjesto povijesti, kad nije prazan. |

`store` je `HistoryStore` iz kojeg čita, `HISTORY` osim ako program preda drugi. `HistoryList` koji otvara je [ListViewer](list-viewer.md) za jedan stupac širi od retka sa svake strane i visok osam redaka, odrezan na granicama dijaloškog okvira.

## Događaji i tipke

| Tipka | Što radi |
|---|---|
| Down u retku ili klik na `▐↓▌` | Bilježi redak i otvara popis |
| Enter, dvoklik | Stavlja stavku u redak, cijelu odabranu, pa je tipkanje zamjenjuje |
| Esc | Zatvara popis; redak ostaje kakav je bio |
| Del | Zaboravlja stavku pod pokazivačem (samo u povijesti) |
| Tipkanje | Pretražuje popis `choices`: prva stavka koja tako počinje |

## Vidi također

- [`History` i `HistoryList` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Baza podataka](../12-database.md)
