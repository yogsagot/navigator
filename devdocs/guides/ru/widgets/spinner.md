<!-- source: b45439e2b546 -->
# Spinner

Одна ячейка, которая вращается, пока идёт работа: для работы, конец которой нельзя предсказать, чтобы окно с
надписью *Reading file* не выглядело зависшей программой. Он сам переходит к следующему кадру каждые `interval`
миллисекунд, пока находится на экране.

![Окно чтения файла, рядом с сообщением вращается индикатор](../../en/widgets/shots/spinner.svg)

## В разметке

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## На Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Он начинает вращаться, когда смонтирован, и останавливается, когда удалён: вручную ничего запускать или
останавливать не нужно. Задайте `interval` равным `0`, чтобы остановить его, или скройте его (`visible`), когда
работа закончена.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `interval` | `100` | Миллисекунды между кадрами; `0` или меньше останавливает его. |
| `frame` | `0` | Какой кадр показан; счёт растёт бесконечно, ячейка показывает его по модулю длины набора. |

| Свойство стиля | По умолчанию | Что это |
|---|---|---|
| `frames` | `auto` | Символы, через которые он проходит: `auto` и `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) или `ascii`. |

Его собственные значения присваиваются после создания (`spinner.interval = 0`), а не передаются ключевыми
аргументами.

## См. также

- [`Spinner` в справочнике по библиотеке](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) для работы известной длины
- [Timer](timer.md), который работает по тем же часам
