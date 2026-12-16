<!-- source: 712ab3f62a2c -->
# HistoryList

Мурда терилген саптардын тизмеси, киргизүү сабынын жанындагы `▐↓▌` баскычы аны саптын үстүнө ачат: Turbo Vision'дун `THistory` жана `THistoryWindow` класстары. Сиз баскычты, `History` виджетин, коёсуз; тизме, `HistoryList`, -- ал ачкан нерсе. Бир эле `history_id` атаган ар бир баскыч бир тизмени бөлүшөт, ал сеанстар ортосунда маалымат базасында сакталат.

![Тарыхы саптын үстүнө ачылган "Find" диалогу, курсор экинчи элементте](../../en/widgets/shots/history-list.svg)

## Белгилөөдө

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

Баскыч өз сабынан дароо кийин келет жана сапты `link` аркылуу атайт. [Field](field.md) -- аталыш, сап жана ушул баскыч бирге: талаада `history_id: "find"` болсо жетиштүү.

## Python'до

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

`HISTORY` -- ар бир баскыч колдонгон сактагыч: `add(id, text)` сапты эң үстүнө коёт (тизме жыйырманы сактайт, эң жаңысы биринчи), `entries(id)` бирин кайра окуйт, `remove` жана `clear` унутат. Сүрөттөгү тизмени `History.open()` ачкан, саптагы Down кылгандай. Ал адегенде саптын өз `on_key` текстин жазып алган, ошондуктан тизме экинчи элементте, андан мурункусунда ачылат.

Терилгенди эстеп калуу үчүн мындан ары эч нерсе кылуунун кереги жок: диалогду кабыл алуу тарыхы бар ар бир сапты жазат, аны жокко чыгаруу эч нерсе жазбайт. Муну өзүңүз кылуу үчүн `button.record()` чакырыңыз.

### Анын ордуна туруктуу тизме

`choices` берилген баскыч тарыхтын ордуна ошолорду ачат: программа берген тизме, мисалы файлды кимге берсе болот, ошол колдонуучулар. Ал эч нерсе жазбайт, сап кармап турган элементте ачылат, ал эми терүү анда издейт.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Касиеттер

`History`, баскыч:

| Касиет | Демейки | Эмне |
|---|---|---|
| `link` | `None` | Тексти эстелген жана алмаштырылган [InputLine](input-line.md). |
| `history_id` | `""` | Кайсы тизме; ошол эле id атаган ар бир баскыч аны бөлүшөт. |
| `choices` | `[]` | Бош эмес болсо, тарыхтын ордуна ачыла турган туруктуу тизме. |

`store` -- ал окуган `HistoryStore`, программа башкасын бербесе `HISTORY`. Ал ачкан `HistoryList` -- саптан ар бир жагында бир мамыча кеңирээк жана сегиз сап бийиктиктеги [ListViewer](list-viewer.md), диалогдун чегинде кесилет.

## Окуялар жана баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Саптагы Down же `▐↓▌` баскычын чыкылдатуу | Сапты жазат жана тизмени ачат |
| Enter, кош чыкылдатуу | Элементти сапка толугу менен тандалган түрдө коёт, ошондуктан терүү аны алмаштырат |
| Esc | Тизмени жабат; сап кандай болсо, ошондой калат |
| Del | Курсордун астындагы элементти унутат (тарыхта гана) |
| Терүү | `choices` тизмесинде издейт: ушундай башталган биринчи элемент |

## Ошондой эле караңыз

- [`History` жана `HistoryList` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Маалымат базасы](../12-database.md)
