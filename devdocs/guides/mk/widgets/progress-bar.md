<!-- source: 78e589ee2582 -->
# ProgressBar

Лента што се полни како што се завршува работата: `value` од `total`, исцртана со знаците за мерач на DOS Navigator,
`█` за завршениот дел и `▒` за остатокот. Долга е колку што ќе каже оној што ја поставува; процентот или бројот покрај
неа ги пишувате вие.

![Дијалог што копира датотеки, неговата лента полна две петтини и 40% под неа](../../en/widgets/shots/progress-bar.svg)

## Во јазикот за означување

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

Врзете ги `value` и `total` за она што ја брои работата; лентата повторно се исцртува секогаш кога ќе се промени едното
или другото.

## Во Python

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

Работата што се врши во нишка известува во обични полиња; копирајте ги во `value` на циклусот (тајмер или објавен
настан), никогаш од самата нишка.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `value` | `0` | Колку напреднала работата. |
| `total` | `0` | Докаде оди. `0` или помалку е работа без ништо во неа, прикажана како завршена. |
| `fraction` | пресметано | Колку е завршено, од 0 до 1. |
| `percent` | пресметано | Цел процент, заокружен надолу: 100 само кога е завршено. |

| Својство на стилот | Основно | Што е |
|---|---|---|
| `chars` | `dos` | Знаците: `dos` (`█▒`) или `ascii` (`#.`). |
| `::done` (дел) | стилот на виџетот | Завршениот дел, за листот да го обои поинаку од остатокот. |

Нејзината висина по основно е еден ред. Без свој `tooltip`, кога глушецот ќе застане на неа, покажува точно колку е
завршено, од колку и колку останува.

## Видете исто така

- [`ProgressBar` во референцата за библиотеката](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) за работа чиј крај не може да се предвиди
- [Циклусот на настани](../02-event-loop.md) за известување од нишка
