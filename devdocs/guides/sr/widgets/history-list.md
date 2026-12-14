<!-- source: 712ab3f62a2c -->
# HistoryList

Списак раније откуцаних редова, који дугме `▐↓▌` поред реда за унос отвара преко њега: `THistory` и
`THistoryWindow` из Turbo Vision-а. Ви постављате дугме, `History`; списак, `HistoryList`, јесте оно што оно отвара.
Сва дугмад која наводе исти `history_id` деле један списак, који се између сесија чува у бази података.

![Дијалог „Find“ са историјом отвореном преко реда, курсор на другој ставци](../../en/widgets/shots/history-list.svg)

## У означавању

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

Дугме иде одмах после свог реда и именује га помоћу `link`. [Field](field.md) је натпис, ред и ово дугме у једном:
`history_id: "find"` на пољу је све што је потребно.

## У Python-у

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

`HISTORY` је складиште које користи свако дугме: `add(id, text)` ставља ред на врх (списак чува двадесет, најновије
прво), `entries(id)` чита један списак, `remove` и `clear` бришу. Списак на слици отворио је `History.open()`, као што
то чини Down у реду. Он је најпре забележио сопствени `on_key` реда, па се списак отвара на другој ставци, оној пре
тога.

Да би се запамтило откуцано, ништа више не треба радити: прихватање дијалога бележи сваки ред са историјом, а
отказивање не бележи ништа. Позовите `button.record()` да бисте то урадили сами.

### Уместо тога, сталан списак

Дугме коме је дат `choices` уместо историје отвара те ставке: списак који програм предаје, на пример кориснике којима
датотека може бити дата. Оно ништа не бележи, отвара се на ставци коју ред већ садржи, а куцање претражује списак.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Својства

`History`, дугме:

| Својство | Подразумевано | Шта је |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md) чији текст памти и замењује. |
| `history_id` | `""` | Који списак; деле га сва дугмад која наводе исти id. |
| `choices` | `[]` | Сталан списак који се отвара уместо историје, када није празан. |

`store` је `HistoryStore` који дугме чита, `HISTORY` осим ако програм не преда неки други. `HistoryList` који отвара
је [ListViewer](list-viewer.md) за по једну колону шири од реда са сваке стране и висок осам редова, одсечен на
границама дијалога.

## Догађаји и тастери

| Тастер | Шта ради |
|---|---|
| Down у реду или клик на `▐↓▌` | Бележи ред и отвара списак |
| Enter, двоклик | Ставља ставку у ред, изабрану целу, па је куцање замењује |
| Esc | Затвара списак; ред остаје какав је био |
| Del | Брише ставку под курсором (само у историји) |
| Куцање | Претражује списак `choices`: прва ставка која тако почиње |

## Видети такође

- [`History` и `HistoryList` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [База података](../12-database.md)
