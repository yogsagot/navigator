<!-- source: b45439e2b546 -->
# Spinner

Једна ћелија која се окреће док рад траје: за рад чији се крај не може предвидети, да оквир који каже *Reading
file* не би изгледао као програм који је стао. Сам прелази на следећи кадар, сваких `interval` милисекунди, док је
на екрану.

![Оквир који чита датотеку, са индикатором који се окреће поред поруке](../../en/widgets/shots/spinner.svg)

## У означавању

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

## У Python-у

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

Почиње да се окреће када се монтира и стаје када се уклони: ништа не треба ручно покретати ни заустављати.
Поставите `interval` на `0` да бисте га зауставили или га сакријте (`visible`) када се рад заврши.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `interval` | `100` | Милисекунде између кадрова; `0` или мање га зауставља. |
| `frame` | `0` | Који се кадар приказује; броји унедоглед, а ћелија га приказује по модулу дужине скупа. |

| Својство стила | Подразумевано | Шта је |
|---|---|---|
| `frames` | `auto` | Знакови кроз које се окреће: `auto` и `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) или `ascii`. |

Његове сопствене вредности се додељују после конструисања (`spinner.interval = 0`), а не прослеђују као именовани
аргументи.

## Видети такође

- [`Spinner` у референтном приручнику библиотеке](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) за рад чија је дужина позната
- [Timer](timer.md), који ради на истом сату
