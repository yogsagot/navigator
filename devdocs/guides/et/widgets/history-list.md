<!-- source: 712ab3f62a2c -->
# HistoryList

Varem sisestatud ridade loend, mille sisestusrea kõrval olev nupp `▐↓▌` avab rea kohale: Turbo Visioni `THistory` ja
`THistoryWindow`. Teie paigutate nupu, `History`; loend, `HistoryList`, on see, mida nupp avab. Kõik nupud, mis
nimetavad sama `history_id`, jagavad üht loendit, mida hoitakse seansside vahel andmebaasis.

![Dialoogiaken „Find“, mille ajalugu on avatud rea kohal, kursor teisel kirjel](../../en/widgets/shots/history-list.svg)

## Märgistuses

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

Nupp tuleb kohe oma rea järel ja nimetab rea omadusega `link`. [Field](field.md) on pealdis, rida ja see nupp ühes:
väljal piisab `history_id: "find"`.

## Pythonis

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

`HISTORY` on hoidla, mida kasutab iga nupp: `add(id, text)` paneb rea kõige peale (loend hoiab kahtkümmet, uusim
esimesena), `entries(id)` loeb loendi tagasi, `remove` ja `clear` unustavad. Pildil oleva loendi avas
`History.open()`, nagu teeb reas Down. See salvestas kõigepealt rea enda `on_key`, nii et loend avaneb teisel kirjel,
sellel, mis oli enne.

Sisestatu meelespidamiseks pole vaja midagi rohkem teha: dialoogiakna kinnitamine salvestab iga ajalooga rea ja
loobumine ei salvesta midagi. Ise tegemiseks kutsuge välja `button.record()`.

### Selle asemel fikseeritud loend

Nupp, millele on antud `choices`, avab ajaloo asemel need: loendi, mille programm annab, näiteks kasutajad, kellele
faili võib anda. See ei salvesta midagi, avaneb kirjel, mis reas juba on, ja tippimine otsib selles.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Omadused

`History`, nupp:

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), mille teksti see meeles peab ja asendab. |
| `history_id` | `""` | Milline loend; kõik nupud, mis nimetavad sama id-d, jagavad seda. |
| `choices` | `[]` | Fikseeritud loend, mis avatakse ajaloo asemel, kui see pole tühi. |

`store` on `HistoryStore`, mida see loeb, `HISTORY`, kui programm ei anna teist. `HistoryList`, mille see avab, on
[ListViewer](list-viewer.md), mis on reast kummalgi pool ühe veeru võrra laiem ja kaheksa rida kõrge, dialoogiakna
piiridesse kärbitud.

## Sündmused ja klahvid

| Klahv | Mida see teeb |
|---|---|
| Down reas või klõps nupul `▐↓▌` | Salvestab rea ja avab loendi |
| Enter, topeltklõps | Paneb kirje reale, tervikuna valituna, nii et tippimine asendab selle |
| Esc | Sulgeb loendi; rida jääb, nagu oli |
| Del | Unustab kursori all oleva kirje (ainult ajaloos) |
| Tippimine | Otsib `choices`-loendist: esimene kirje, mis nii algab |

## Vaata ka

- [`History` ja `HistoryList` teegi teatmikus](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Andmebaas](../12-database.md)
