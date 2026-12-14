<!-- source: 78e589ee2582 -->
# ProgressBar

Лента, която се запълва с напредването на работата: `value` от `total`, нарисувана със знаците за индикатор на DOS
Navigator, `█` за свършената част и `▒` за останалото. Дълга е колкото каже този, който я поставя; процентът или
броят до нея пишете вие.

![Диалогов прозорец, който копира файлове, лентата му запълнена на две пети и 40% под нея](../../en/widgets/shots/progress-bar.svg)

## В маркирането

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

Обвържете `value` и `total` с това, което брои работата; лентата се прерисува всеки път, когато някое от двете се
промени.

## В Python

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

Работа, вършена в нишка, докладва в обикновени полета; копирайте ги във `value` в цикъла (таймер или изпратено
събитие), никога от самата нишка.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `value` | `0` | Докъде е стигнала работата. |
| `total` | `0` | Докъде стига тя. `0` или по-малко е работа без съдържание, показана като свършена. |
| `fraction` | изчислява се | Колко е свършено, от 0 до 1. |
| `percent` | изчислява се | Цели проценти, закръглени надолу: 100 само при завършване. |

| Свойство на стила | По подразбиране | Какво е |
|---|---|---|
| `chars` | `dos` | Знаците: `dos` (`█▒`) или `ascii` (`#.`). |
| Част `::done` | стилът на уиджета | Свършената част, за да може стиловият лист да я оцвети отделно от останалото. |

Височината ѝ по подразбиране е един ред. Без собствен `tooltip`, задържането на мишката върху нея показва точно колко е
свършено, от колко и колко остава.

## Вижте също

- [`ProgressBar` в справочника на библиотеката](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) за работа, чийто край не може да се предвиди
- [Цикълът на събитията](../02-event-loop.md) за докладване от нишка
