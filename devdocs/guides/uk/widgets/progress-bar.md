<!-- source: 78e589ee2582 -->
# ProgressBar

Смуга, що заповнюється в міру виконання роботи: `value` із `total`, намальована символами індикатора DOS Navigator — `█` для виконаної частини і `▒` для решти. Вона завдовжки стільки, скільки скаже той, хто її розміщує; відсоток чи лічильник поруч пишете ви самі.

![Діалог копіювання файлів, смуга заповнена на дві п'ятих, під нею 40%](../../en/widgets/shots/progress-bar.svg)

## У розмітці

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

Прив'яжіть `value` і `total` до того, що рахує роботу; смуга перемальовується щоразу, коли змінюється будь-яке з них.

## У Python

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

Робота в потоці звітує у звичайні поля; копіюйте їх у `value` в циклі подій (таймером або надісланою подією), ніколи не з самого потоку.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `value` | `0` | Наскільки просунулася робота. |
| `total` | `0` | Скільки її всього. `0` або менше — робота, у якій нічого немає; показується як виконана. |
| `fraction` | обчислювана | Яку частку виконано, від 0 до 1. |
| `percent` | обчислювана | Цілий відсоток, округлений униз: 100 лише після завершення. |

| Властивість стилю | Типово | Що це |
|---|---|---|
| `chars` | `dos` | Символи: `dos` (`█▒`) або `ascii` (`#.`). |
| Частина `::done` | стиль віджета | Виконана частина, щоб таблиця стилів могла розфарбувати її окремо від решти. |

Типово її висота — один рядок. Якщо власного `tooltip` немає, наведення миші на неї показує точно, скільки виконано, із скількох і скільки лишилося.

## Див. також

- [`ProgressBar` у довіднику бібліотеки](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) — для роботи, кінця якої не можна передбачити
- [Цикл подій](../02-event-loop.md) — про звітування з потоку
