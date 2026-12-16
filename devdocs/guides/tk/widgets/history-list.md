<!-- source: 712ab3f62a2c -->
# HistoryList

Öň ýazylan setirleriň sanawy, girizme setiriniň üstüne onuň ýanyndaky `▐↓▌` düwmesi bilen aşak açylýar: Turbo Vision-yň `THistory` we `THistoryWindow`-y. Siz düwmäni, `History`-ni ýerleşdirýärsiňiz; sanaw, `HistoryList`, onuň açýan zadydyr. Şol bir `history_id`-ni atlandyrýan her düwme seanslaryň arasynda maglumat bazasynda saklanýan bir sanawy paýlaşýar.

![Taryhy setiriň üstünde aşak açylan «Find» dialog penjiresi, kursor ikinji ýazgyda](../../en/widgets/shots/history-list.svg)

## Belgilemede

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

Düwme öz setiriniň yzyndan gelýär we setiri `link` bilen atlandyrýar. [Field](field.md) ýazgy, setir we şu düwme bir ýerde: meýdanda `history_id: "find"` ýazmak ýeterlikdir.

## Python-da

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

`HISTORY` her düwmäniň ulanýan ammarydyr: `add(id, text)` setiri iň ýokarky ýere goýýar (sanaw iň täzesi birinji bolup ýigrimisini saklaýar), `entries(id)` birini yzyna okaýar, `remove` we `clear` ýatdan çykarýar. Suratdaky sanaw, setirde Down düwmesiniň edişi ýaly, `History.open()` bilen aşak açyldy. Ol ilki setiriň öz `on_key`-ini ýazga aldy, şonuň üçin sanaw ikinji ýazgyda, ondan öňküde açylýar.

Ýazylan zady ýatda saklamak üçin başga hiç zat etmek gerek däl: dialog penjiresini kabul etmek taryhy bolan her setiri ýazga alýar, ony ýatyrmak bolsa hiç zady ýazga almaýar. Muny özüňiz etmek üçin `button.record()`-y çagyryň.

### Onuň ýerine üýtgemeýän sanaw

`choices` berlen düwme taryhyň ýerine şolary aşak açýar: programmanyň berýän sanawy, meselem, faýlyň berilip bilinjek ulanyjylary. Ol hiç zady ýazga almaýar, setiriň eýýäm saklaýan ýazgysynda açylýar, ýazmak bolsa onuň içinden gözleýär.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Häsiýetler

`History`, düwme:

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `link` | `None` | Tekstini ýatda saklaýan we çalyşýan [InputLine](input-line.md)-y. |
| `history_id` | `""` | Haýsy sanaw; şol bir id-ni atlandyrýan her düwme ony paýlaşýar. |
| `choices` | `[]` | Boş bolmadyk ýagdaýynda taryhyň ýerine aşak açylýan üýtgemeýän sanaw. |

`store` onuň okaýan `HistoryStore`-ydyr, programma başgasyny bermese `HISTORY`. Onuň aşak açýan `HistoryList`-i setirden her tarapda bir sütün giň we sekiz setir beýik, dialog penjiresiniň çäginde kesilýän [ListViewer](list-viewer.md)-dyr.

## Wakalar we düwmeler

| Düwme | Näme edýär |
|---|---|
| Setirde Down ýa-da `▐↓▌`-a basmak | Setiri ýazga alýar we sanawy aşak açýar |
| Enter, iki gezek basmak | Ýazgyny setire goýýar, bütinleýin saýlanan, şonuň üçin ýazmak ony çalyşýar |
| Esc | Sanawy ýapýar; setir öňküsi ýaly galýar |
| Del | Kursoryň astyndaky ýazgyny ýatdan çykarýar (diňe taryhda) |
| Ýazmak | `choices` sanawynyň içinden gözleýär: şeýle başlanýan birinji ýazgy |

## Şeýle hem serediň

- [`History` we `HistoryList` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Maglumat bazasy](../12-database.md)
