<!-- source: 712ab3f62a2c -->
# HistoryList

Anksčiau įvestų eilučių sąrašas, kurį virš įvesties eilutės išskleidžia šalia jos esantis mygtukas `▐↓▌`: Turbo
Vision `THistory` ir `THistoryWindow`. Jūs padedate mygtuką, `History`; sąrašas, `HistoryList`, yra tai, ką jis
atveria. Visi mygtukai, nurodantys tą patį `history_id`, dalijasi vienu sąrašu, saugomu duomenų bazėje tarp seansų.

![Dialogo langas „Find“ su virš eilutės išskleista istorija, žymeklis ant antrojo įrašo](../../en/widgets/shots/history-list.svg)

## Žymėjime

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

Mygtukas rašomas iškart po savo eilutės ir nurodo ją per `link`. [Field](field.md) – tai antraštė, eilutė ir šis
mygtukas viename: laukui pakanka `history_id: "find"`.

## Python kalba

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

`HISTORY` yra saugykla, kurią naudoja kiekvienas mygtukas: `add(id, text)` įdeda eilutę į viršų (sąrašas laiko
dvidešimt, naujausios pirmos), `entries(id)` ją perskaito, `remove` ir `clear` pamiršta. Paveikslėlio sąrašą
išskleidė `History.open()`, kaip tai daro Down eilutėje. Jis pirmiausia įrašė pačios eilutės `on_key`, todėl sąrašas
atsiveria ant antrojo įrašo, ankstesniojo.

Kad būtų įsimenama tai, kas įvesta, daugiau nieko daryti nereikia: priėmus dialogo langą įrašoma kiekviena eilutė su
istorija, o atšaukus – nieko. Norėdami tai padaryti patys, iškvieskite `button.record()`.

### Vietoj to – fiksuotas sąrašas

Mygtukas, kuriam duoti `choices`, išskleidžia juos vietoj istorijos: sąrašą, kurį perduoda programa, pavyzdžiui,
naudotojus, kuriems galima atiduoti failą. Jis nieko neįrašo, atsiveria ant įrašo, kurį eilutė jau turi, o rašymas
jame ieško.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Savybės

`History`, mygtukas:

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), kurios tekstą jis įsimena ir pakeičia. |
| `history_id` | `""` | Kuris sąrašas; visi mygtukai, nurodantys tą patį id, juo dalijasi. |
| `choices` | `[]` | Fiksuotas sąrašas, išskleidžiamas vietoj istorijos, kai jis netuščias. |

`store` yra `HistoryStore`, kurį jis skaito, `HISTORY`, nebent programa perduoda kitą. Jo išskleidžiamas
`HistoryList` yra [ListViewer](list-viewer.md), iš abiejų pusių vienu stulpeliu platesnis už eilutę ir aštuonių
eilučių aukščio, apkarpytas pagal dialogo langą.

## Įvykiai ir klavišai

| Klavišas | Ką jis daro |
|---|---|
| Down eilutėje arba spustelėjimas ant `▐↓▌` | Įrašo eilutę ir išskleidžia sąrašą |
| Enter, dvigubas spustelėjimas | Įdeda įrašą į eilutę, visą pažymėtą, kad rašymas jį pakeistų |
| Esc | Uždaro sąrašą; eilutė lieka tokia, kokia buvo |
| Del | Pamiršta įrašą po žymekliu (tik istorijoje) |
| Rašymas | Ieško `choices` sąraše: pirmasis įrašas, kuris taip prasideda |

## Taip pat žr.

- [`History` ir `HistoryList` bibliotekos žinyne](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Duomenų bazė](../12-database.md)
