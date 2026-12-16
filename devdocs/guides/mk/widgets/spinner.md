<!-- source: b45439e2b546 -->
# Spinner

Една ќелија што се врти додека трае работата: за работа чијшто крај не може да се предвиди, за кутија што пишува
*Reading file* да не изгледа како програма што закочила. Сама продолжува на секои `interval` милисекунди, додека е
на екранот.

![Кутија што чита датотека, со индикатор што се врти покрај нејзината порака](../../en/widgets/shots/spinner.svg)

## Во јазикот за означување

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

## Во Python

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

Почнува да се врти кога ќе се монтира и запира кога ќе се отстрани: нема ништо за рачно стартување или
запирање. Поставете `interval` на `0` за да ја запрете, или скријте ја (`visible`) штом работата заврши.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `interval` | `100` | Милисекунди меѓу кадрите; `0` или помалку ја запира. |
| `frame` | `0` | Кој кадар се прикажува; брои нагоре засекогаш, а ќелијата го прикажува по модул на должината на множеството. |

| Својство на стилот | Основно | Што е |
|---|---|---|
| `frames` | `auto` | Знаците низ кои се врти: `auto` и `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) или `ascii`. |

Нејзините сопствени вредности се доделуваат по конструкцијата (`spinner.interval = 0`), не се предаваат како
клучни зборови.

## Видете исто така

- [`Spinner` во референцата за библиотеката](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) за работа чијашто должина е позната
- [Timer](timer.md), кој работи на истиот часовник
