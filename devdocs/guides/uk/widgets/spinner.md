<!-- source: b45439e2b546 -->
# Spinner

Одна клітинка, що обертається, поки триває робота: для роботи, кінець якої не можна передбачити, щоб вікно з
написом *Читання файлу* не виглядало як зависла програма. Вона рухається сама, кожні `interval` мілісекунд, поки
перебуває на екрані.

![Вікно, що читає файл, поруч із повідомленням обертається індикатор](../../en/widgets/shots/spinner.svg)

## У розмітці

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

## У Python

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

Індикатор починає обертатися, коли його змонтовано, і зупиняється, коли його вилучено: нічого не треба запускати чи
зупиняти вручну. Задайте `interval` рівним `0`, щоб зупинити його, або приховайте його (`visible`), щойно роботу
завершено.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `interval` | `100` | Мілісекунди між кадрами; `0` або менше зупиняє його. |
| `frame` | `0` | Який кадр показано; лічильник зростає без кінця, клітинка показує його за модулем довжини набору. |

| Властивість стилю | Типово | Що це |
|---|---|---|
| `frames` | `auto` | Символи, якими він обертається: `auto` і `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) або `ascii`. |

Його власні значення присвоюють після створення (`spinner.interval = 0`), а не передають як ключові аргументи.

## Див. також

- [`Spinner` у довіднику бібліотеки](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) для роботи, тривалість якої відома
- [Timer](timer.md), який працює на тому самому годиннику
