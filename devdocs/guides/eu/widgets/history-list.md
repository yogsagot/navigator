<!-- source: 712ab3f62a2c -->
# HistoryList

Aurretik idatzitako lerroen zerrenda, sarrera-lerro baten gainean haren ondoko `▐↓▌` botoiak zabaltzen duena: Turbo
Vision-en `THistory` eta `THistoryWindow`. Zuk botoia kokatzen duzu, `History` bat; zerrenda, `HistoryList` bat, hark
irekitzen duena da. `history_id` bera izendatzen duten botoi guztiek zerrenda bakarra partekatzen dute, datu-basean
saioen artean gordeta.

![«Find» elkarrizketa-koadro bat, bere historia lerroaren gainean zabalduta eta kurtsorea bigarren sarreran](../../en/widgets/shots/history-list.svg)

## Markaketan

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

Botoia bere lerroaren ondoren berehala doa eta lerroa `link` propietatearekin izendatzen du. [Field](field.md) bat
etiketa bat, lerro bat eta botoi hau dira bat eginda: eremu batean `history_id: "find"` jartzea besterik ez da behar.

## Pythonen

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

`HISTORY` botoi guztiek erabiltzen duten biltegia da: `add(id, text)` metodoak lerro bat goian jartzen du (zerrenda
batek hogei gordetzen ditu, berriena lehena), `entries(id)` metodoak bat irakurtzen du, `remove` eta `clear` metodoek
ahazten dute. Irudiko zerrenda `History.open()` metodoak zabaldu zuen, lerroan Down teklak egiten duen bezala. Lehenik
lerroaren beraren `on_key` gorde zuen; beraz, zerrenda bigarren sarreran irekitzen da, aurrekoan.

Ez da ezer gehiago egin behar idatzitakoa gogoratzeko: elkarrizketa-koadroa onartzeak historia duen lerro guztiak
gordetzen ditu, eta bertan behera uzteak ez du ezer gordetzen. Deitu `button.record()` metodoari zuk zeuk egiteko.

### Horren ordez, zerrenda finko bat

`choices` jasotzen duen botoi batek horiek zabaltzen ditu historia baten ordez: programak ematen duen zerrenda bat,
adibidez fitxategi bat eman dakiekeen erabiltzaileak. Ez du ezer gordetzen, lerroak dagoeneko duen sarreran irekitzen
da, eta idazteak bertan bilatzen du.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Propietateak

`History`, botoia:

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `link` | `None` | Bere testua gogoratu eta ordezkatzen duen [InputLine](input-line.md) widgeta. |
| `history_id` | `""` | Zein zerrenda; id bera izendatzen duten botoi guztiek partekatzen dute. |
| `choices` | `[]` | Historiaren ordez zabaltzeko zerrenda finkoa, hutsik ez dagoenean. |

`store` irakurtzen duen `HistoryStore` biltegia da, `HISTORY`, programak beste bat ematen ez badu. Zabaltzen duen
`HistoryList` [ListViewer](list-viewer.md) bat da, alde bakoitzean lerroa baino zutabe bat zabalagoa eta zortzi
errenkadako altuerakoa, elkarrizketa-koadroaren mugetara moztua.

## Gertaerak eta teklak

| Tekla | Zer egiten duen |
|---|---|
| Down lerroan, edo klik bat `▐↓▌` gainean | Lerroa gordetzen du eta zerrenda zabaltzen du |
| Enter, klik bikoitz bat | Sarrera lerroan jartzen du, osorik hautatuta, idazteak ordezka dezan |
| Esc | Zerrenda ixten du; lerroa zegoen bezala geratzen da |
| Del | Kurtsorearen azpiko sarrera ahazten du (historia batean soilik) |
| Idaztea | `choices` zerrenda batean bilatzen du: horrela hasten den lehen sarrera |

## Ikusi hauek ere

- [`History` eta `HistoryList` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Datu-basea](../12-database.md)
