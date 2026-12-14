<!-- source: 78e589ee2582 -->
# ProgressBar

Полоса, которая заполняется по мере выполнения работы: `value` из `total`, нарисованная символами индикатора DOS
Navigator, `█` для сделанной части и `▒` для остального. Её длина — та, что задаёт размещающий её; процент или
счётчик рядом с ней вы пишете сами.

![Диалог копирования файлов: полоса заполнена на две пятых, под ней 40%](../../en/widgets/shots/progress-bar.svg)

## В разметке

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

Привяжите `value` и `total` к тому, что считает работу; полоса перерисовывается при изменении любого из них.

## На Python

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

Работа, выполняемая в потоке, сообщает о ходе в простые поля; копируйте их в `value` в цикле событий (таймером или
отправленным событием), никогда не из самого потока.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `value` | `0` | Сколько работы сделано. |
| `total` | `0` | Сколько её всего. `0` или меньше — работа, в которой ничего нет; показывается как выполненная. |
| `fraction` | вычисляемое | Какая доля сделана, от 0 до 1. |
| `percent` | вычисляемое | Целые проценты с округлением вниз: 100 только по завершении. |

| Свойство стиля | По умолчанию | Что это |
|---|---|---|
| `chars` | `dos` | Символы: `dos` (`█▒`) или `ascii` (`#.`). |
| Часть `::done` | стиль виджета | Сделанная часть, чтобы таблица стилей раскрасила её отдельно от остального. |

По умолчанию её высота — одна строка. Если у неё нет собственного `tooltip`, указатель мыши, задержанный на ней,
показывает, сколько именно сделано, из скольких и сколько осталось.

## См. также

- [`ProgressBar` в справочнике по библиотеке](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) — для работы, конец которой предсказать нельзя
- [Цикл событий](../02-event-loop.md) — о сообщениях о ходе работы из потока
