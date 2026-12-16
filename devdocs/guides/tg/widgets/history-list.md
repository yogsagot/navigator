<!-- source: 712ab3f62a2c -->
# HistoryList

Рӯйхати сатрҳои пештар чопшуда, ки тугмаи `▐↓▌`-и паҳлӯи сатри ворид онро болои сатр мекушояд: `THistory` ва
`THistoryWindow`-и Turbo Vision. Шумо тугма, яъне `History`-ро ҷойгир мекунед; рӯйхат, яъне `HistoryList`, он чизест,
ки тугма мекушояд. Ҳамаи тугмаҳое, ки ҳамон як `history_id`-ро номбар мекунанд, як рӯйхатро муштарак истифода
мебаранд, ки байни сессияҳо дар пойгоҳи дода нигоҳ дошта мешавад.

![Равзанаи гуфтугӯи «Find» бо таърихи болои сатр кушодашуда, курсор дар унсури дуюм](../../en/widgets/shots/history-list.svg)

## Дар нишонагузорӣ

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

Тугма бевосита пас аз сатри худ меояд ва сатрро бо `link` ном мебарад. [Field](field.md) навиштаҷот, сатр ва ин
тугма дар якҷоя аст: `history_id: "find"` дар майдон ҳамаи он чизест, ки лозим аст.

## Дар Python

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

`HISTORY` анборест, ки ҳар тугма истифода мебарад: `add(id, text)` сатрро ба боло мегузорад (рӯйхат бист сатрро нигоҳ
медорад, навтаринаш дар аввал), `entries(id)` якеро бозпас мехонад, `remove` ва `clear` фаромӯш мекунанд. Рӯйхати
тасвирро `History.open()` кушодааст, чунон ки Down дар сатр мекунад. Он аввал `on_key`-и худи сатрро сабт кард,
бинобар ин рӯйхат дар унсури дуюм, яъне унсури пешина, кушода мешавад.

Барои дар хотир нигоҳ доштани матни чопшуда дигар коре кардан лозим нест: қабул кардани равзанаи гуфтугӯ ҳар сатри
таърихдорро сабт мекунад, бекор кардани он ҳеҷ чизро сабт намекунад. Барои худатон сабт кардан `button.record()`-ро
даъват кунед.

### Ба ҷояш рӯйхати собит

Тугмае, ки ба он `choices` дода шудааст, ба ҷои таърих онҳоро мекушояд: рӯйхате, ки барнома медиҳад, масалан
корбароне, ки файл метавонад ба онҳо дода шавад. Он ҳеҷ чизро сабт намекунад, дар унсуре кушода мешавад, ки сатр аллакай
дорад, ва чоп кардан дар он ҷустуҷӯ мекунад.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Хосиятҳо

`History`, тугма:

| Хосият | Пешфарз | Чист |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md)-е, ки тугма матни онро дар хотир нигоҳ медорад ва иваз мекунад. |
| `history_id` | `""` | Кадом рӯйхат; ҳамаи тугмаҳое, ки ҳамон як идентификаторро номбар мекунанд, онро муштарак истифода мебаранд. |
| `choices` | `[]` | Рӯйхати собите, ки ба ҷои таърих кушода мешавад, вақте ки холӣ нест. |

`store` `HistoryStore`-ест, ки тугма мехонад, `HISTORY`, агар барнома дигареро надиҳад. `HistoryList`-е, ки тугма
мекушояд, [ListViewer](list-viewer.md)-ест, ки аз ҳар ду тараф як сутун аз сатр паҳнтар ва ҳашт сатр баланд аст ва
бо ҳудуди равзанаи гуфтугӯ бурида мешавад.

## Ҳодисаҳо ва тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Down дар сатр, ё зер кардан дар `▐↓▌` | Сатрро сабт мекунад ва рӯйхатро мекушояд |
| Enter, ду бор зер кардан | Унсурро ба сатр мегузорад, пурра интихобшуда, то чоп кардан онро иваз кунад |
| Esc | Рӯйхатро мепӯшад; сатр ҳамон тавр, ки буд, мемонад |
| Del | Унсури зери курсорро фаромӯш мекунад (танҳо дар таърих) |
| Чоп кардан | Дар рӯйхати `choices` ҷустуҷӯ мекунад: унсури аввале, ки ҳамин тавр оғоз мешавад |

## Инчунин нигаред

- [`History` ва `HistoryList` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Пойгоҳи дода](../12-database.md)
