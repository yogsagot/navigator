<!-- source: 78e589ee2582 -->
# ProgressBar

Трака која се пуни како посао одмиче: `value` од `total`, исцртана знаковима мерача програма DOS Navigator, `█` за
урађени део и `▒` за остатак. Дугачка је колико каже онај ко је поставља; проценат или број поред ње пишете сами.

![Дијалог који копира датотеке, трака попуњена две петине и испод ње 40%](../../en/widgets/shots/progress-bar.svg)

## У означавању

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

Вежите `value` и `total` за оно што броји посао; трака се поново исцртава кад год се било које од њих промени.

## У Python-у

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Посао који се ради у нити јавља напредак у обична поља; копирајте их у `value` на петљи (тајмером или послатим
догађајем), никада из саме нити.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `value` | `0` | Докле је посао стигао. |
| `total` | `0` | Докле посао иде. `0` или мање је посао без ичега у њему, приказан као завршен. |
| `fraction` | израчунато | Колико је урађено, од 0 до 1. |
| `percent` | израчунато | Цео проценат, заокружен наниже: 100 тек када је завршено. |

| Својство стила | Подразумевано | Шта је |
|---|---|---|
| `chars` | `dos` | Знакови: `dos` (`█▒`) или `ascii` (`#.`). |
| део `::done` | стил виџета | Урађени део, да би га табела стилова обојила засебно од остатка. |

Висина му је подразумевано један ред. Без сопственог `tooltip`, када миш мирује на њему, приказује тачно колико је
урађено, од колико и шта је преостало.

## Видети такође

- [`ProgressBar` у референтном приручнику библиотеке](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) за посао чији се крај не може предвидети
- [Петља догађаја](../02-event-loop.md) за јављање из нити
