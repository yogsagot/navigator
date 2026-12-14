<!-- source: 712ab3f62a2c -->
# HistoryList

Iepriekš ierakstīto rindu saraksts, ko pār ievades rindu nolaiž poga `▐↓▌` blakus tai: Turbo Vision `THistory` un
`THistoryWindow`. Jūs izvietojat pogu, `History`; saraksts, `HistoryList`, ir tas, ko tā atver. Visas pogas, kas
nosauc vienu un to pašu `history_id`, dala vienu sarakstu, kas starp sesijām tiek glabāts datubāzē.

![Dialogs "Meklēt" ar vēsturi, nolaistu pār rindu, kursors uz otrā ieraksta](../../en/widgets/shots/history-list.svg)

## Iezīmēšanā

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

Poga nāk tūlīt aiz savas rindas un nosauc rindu ar `link`. [Field](field.md) ir paraksts, rinda un šī poga vienā:
laukam pietiek ar `history_id: "find"`.

## Python kodā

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

`HISTORY` ir krātuve, ko izmanto visas pogas: `add(id, text)` noliek rindu augšā (saraksts patur divdesmit, jaunākās
pirmās), `entries(id)` vienu nolasa atpakaļ, `remove` un `clear` aizmirst. Attēla sarakstu nolaida `History.open()`,
tāpat kā to dara Down rindā. Tas vispirms ierakstīja pašas rindas `on_key`, tāpēc saraksts atveras uz otrā ieraksta,
iepriekšējā.

Lai atcerētos ierakstīto, nekas vairāk nav jādara: dialoga apstiprināšana ieraksta katru rindu ar vēsturi, un tā
atcelšana neieraksta neko. Izsauciet `button.record()`, lai to izdarītu pats.

### Fiksēts saraksts tās vietā

Poga, kurai dotas `choices`, nolaiž tās vēstures vietā: sarakstu, ko iedod programma, piemēram, lietotājus, kuriem
failu var atdot. Tā neko neieraksta, atveras uz ieraksta, kas jau ir rindā, un rakstīšana tajā meklē.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Īpašības

`History`, poga:

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), kuras tekstu tā atceras un aizstāj. |
| `history_id` | `""` | Kurš saraksts; visas pogas, kas nosauc to pašu id, to dala. |
| `choices` | `[]` | Fiksēts saraksts, ko nolaist vēstures vietā, ja tas nav tukšs. |

`store` ir `HistoryStore`, ko tā lasa, `HISTORY`, ja vien programma neiedod citu. `HistoryList`, ko tā nolaiž, ir
[ListViewer](list-viewer.md), katrā pusē par vienu kolonnu platāks par rindu un astoņas rindas augsts, apgriezts
līdz dialogam.

## Notikumi un taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Down rindā vai klikšķis uz `▐↓▌` | Ieraksta rindu un nolaiž sarakstu |
| Enter, dubultklikšķis | Ieliek ierakstu rindā, atlasītu visu, tāpēc rakstīšana to aizstāj |
| Esc | Aizver sarakstu; rinda paliek, kāda bija |
| Del | Aizmirst ierakstu zem kursora (tikai vēsturē) |
| Rakstīšana | Meklē `choices` sarakstā: pirmo ierakstu, kas tā sākas |

## Skatīt arī

- [`History` un `HistoryList` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Datubāze](../12-database.md)
