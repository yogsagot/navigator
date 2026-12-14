<!-- source: b45439e2b546 -->
# Spinner

Една клетка, която се върти, докато тече работа: за работа, чийто край не може да се предвиди, така че кутия с текст
*Reading file* да не изглежда като зависнала програма. Тя сама продължава напред на всеки `interval` милисекунди,
докато е на екрана.

![Кутия, която чете файл, с въртящ се индикатор до съобщението ѝ](../../en/widgets/shots/spinner.svg)

## В маркирането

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

## В Python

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

Започва да се върти, когато бъде монтиран, и спира, когато бъде премахнат: нищо не се пуска или спира ръчно.
Задайте `interval` на `0`, за да го спрете на място, или го скрийте (`visible`), щом работата приключи.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `interval` | `100` | Милисекунди между кадрите; `0` или по-малко го спира на място. |
| `frame` | `0` | Кой кадър се показва; брои нагоре безкрайно, клетката го показва по модул дължината на набора. |

| Свойство на стила | По подразбиране | Какво е |
|---|---|---|
| `frames` | `auto` | Знаците, през които се върти: `auto` и `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) или `ascii`. |

Собствените му стойности се присвояват след конструирането (`spinner.interval = 0`), а не се подават като ключови
аргументи.

## Вижте също

- [`Spinner` в справочника на библиотеката](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) за работа с известна продължителност
- [Timer](timer.md), който работи на същия часовник
