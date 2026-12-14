<!-- source: 712ab3f62a2c -->
# HistoryList

Бұрын терілген жолдардың тізімі, оны енгізу жолының үстіне жанындағы `▐↓▌` батырмасы ашады: Turbo Vision-ның
`THistory` және `THistoryWindow`. Сіз батырманы, `History`-ді, орналастырасыз; тізім, `HistoryList`, -- сол батырма
ашатын нәрсе. Бірдей `history_id`-ді атайтын әр батырма бір тізімді ортақ пайдаланады, ол сеанстар арасында
дерекқорда сақталады.

![Тарихы жолдың үстіне ашылған «Find» диалог терезесі, меңзер екінші жазбада тұр](../../en/widgets/shots/history-list.svg)

## Белгілеуде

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

Батырма өз жолынан кейін бірден келеді және жолды `link` арқылы атайды. [Field](field.md) -- жазу, жол және осы
батырма бір жерде: өрістегі `history_id: "find"` жеткілікті.

## Python-да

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

`HISTORY` -- әр батырма пайдаланатын қойма: `add(id, text)` жолды ең жоғарыға қояды (тізім ең жаңасы бірінші
болатындай жиырма жол сақтайды), `entries(id)` біреуін қайта оқиды, `remove` және `clear` ұмытады. Суреттегі
тізімді жолдағы Down сияқты `History.open()` ашқан. Ол алдымен жолдың өз `on_key` мәтінін жазып қойды, сондықтан
тізім екінші жазбада, одан алдыңғысында ашылады.

Терілгенді есте сақтау үшін тағы ештеңе істеудің қажеті жоқ: диалог терезесін қабылдау тарихы бар әр жолды жазып
қояды, ал оны болдырмау ештеңе жазбайды. Мұны өзіңіз істеу үшін `button.record()` шақырыңыз.

### Оның орнына тұрақты тізім

`choices` берілген батырма тарихтың орнына соларды ашады: бағдарлама беретін тізім, мысалы, файлды беруге болатын
пайдаланушылар. Ол ештеңе жазбайды, жолда тұрған жазбада ашылады, ал теру оның ішінен іздейді.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Қасиеттер

`History`, батырма:

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `link` | `None` | Мәтінін есте сақтайтын және ауыстыратын [InputLine](input-line.md). |
| `history_id` | `""` | Қай тізім; бірдей id-ді атайтын әр батырма оны ортақ пайдаланады. |
| `choices` | `[]` | Бос болмаса, тарихтың орнына ашылатын тұрақты тізім. |

`store` -- ол оқитын `HistoryStore`, бағдарлама басқасын бермесе, `HISTORY`. Ол ашатын `HistoryList` -- жолдан
әр жағынан бір бағанға кең және биіктігі сегіз жол болатын, диалог терезесінің шегімен қиылатын
[ListViewer](list-viewer.md).

## Оқиғалар мен пернелер

| Перне | Не істейді |
|---|---|
| Жолдағы Down немесе `▐↓▌` батырмасын шерту | Жолды жазып қояды және тізімді ашады |
| Enter, қос шерту | Жазбаны жолға толығымен белгіленген түрде қояды, сонда теру оны ауыстырады |
| Esc | Тізімді жабады; жол бұрынғыдай қалады |
| Del | Меңзердің астындағы жазбаны ұмытады (тек тарихта) |
| Теру | `choices` тізімінен іздейді: терілгенмен басталатын бірінші жазба |

## Сондай-ақ қараңыз

- [`History` және `HistoryList` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Дерекқор](../12-database.md)
