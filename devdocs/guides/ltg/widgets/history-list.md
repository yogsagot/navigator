<!-- source: 712ab3f62a2c -->
# HistoryList

Agruok īroksteitūs rindu saroksts, kū izmat viers īvodrindys poga `▐↓▌` blokus jai: Turbo Vision `THistory` i
`THistoryWindow`. Jūs izvītojit pogu, `History`; saroksts, `HistoryList`, ir tys, kū jei attaisa. Vysys pogys, kurys
nūsauc tū pošu `history_id`, dola vīnu sarokstu, kū globuoj datubazē storp sesejom.

![Dialogs "Find" ar viers rindys izmastu viesturi, kursors iz ūtrū īrokstu](../../en/widgets/shots/history-list.svg)

## Īzeimēšonā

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

Poga īt tyuleņ piec sovys rindys i nūsauc rindu ar `link`. [Field](field.md) ir paraksts, rinda i itei poga vīnā:
laukam pīteik ar `history_id: "find"`.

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

`HISTORY` ir globuotuve, kū lītoj vysys pogys: `add(id, text)` īlīk rindu viersā (saroksts tur divdesmit, jaunuokuos
pyrmuos), `entries(id)` nūlosa vīnu atpakaļ, `remove` i `clear` aizmierst. Attāla saroksts ir izmasts ar
`History.open()`, kai tū dora Down rindā. Jis pyrmuok īraksteja pošys rindys `on_key`, tuopēc saroksts attaisuos iz ūtrū
īrokstu, tū, kas beja pyrma tuo.

Kab atguoduotu īroksteitū, nikas vairuok nav juodora: dialoga apstyprynuošona īroksta kotru rindu ar viesturi, a juo
atceļšona nikuo naīroksta. Kab tū dareitu pošim, izsaucit `button.record()`.

### Taiņ vītā nūteikts saroksts

Poga, kurai dūti `choices`, izmat tūs viesturis vītā: sarokstu, kū īdūd programa, pīvadumam lītuotuojus, kurim var
nūdūt failu. Jei nikuo naīroksta, attaisuos iz īrokstu, kas jau ir rindā, i raksteišona tymā meklej.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Eipašeibys

`History`, poga:

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), kuruos tekstu jei atguodoj i aizstuoj. |
| `history_id` | `""` | Kurs saroksts; vysys pogys, kurys nūsauc tū pošu id, jū dola. |
| `choices` | `[]` | Nūteikts saroksts, kū izmest viesturis vītā, ka tys nav tukšs. |

`store` ir `HistoryStore`, kū jei lasa, `HISTORY`, ka programa naīdūd cytu. `HistoryList`, kū jei izmat, ir
[ListViewer](list-viewer.md), par vīnu kolonu plotuoks nakai rinda kotrā pusē i ostoņu rindu augsts, apgrīzts piec
dialoga.

## Nūtykumi i tausteni

| Tausteņs | Kū dora |
|---|---|
| Down rindā voi klikšķs iz `▐↓▌` | Īraksteit rindu i izmest sarokstu |
| Enter, dubultklikšķs | Īlikt īrokstu rindā, atzeimātu vysu, tuopēc raksteišona jū aizstuoj |
| Esc | Aiztaiseit sarokstu; rinda palīk taida, kaida beja |
| Del | Aizmierst īrokstu zam kursora (viņ viesturei) |
| Raksteišona | Meklēt `choices` sarokstā: pyrmais īroksts, kas tai suocās |

## Verīs ari

- [`History` i `HistoryList` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Datubaze](../12-database.md)
