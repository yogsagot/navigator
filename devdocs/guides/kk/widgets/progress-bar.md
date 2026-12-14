<!-- source: 78e589ee2582 -->
# ProgressBar

Жұмыс орындалған сайын толатын жолақ: `total` ішінен `value`, DOS Navigator-дың өлшеуіш таңбаларымен сызылады -- орындалған бөлік үшін `█`, қалғаны үшін `▒`. Оның ұзындығы оны орналастырған виджет айтқандай; жанындағы пайызды немесе санды өзіңіз жазасыз.

![Файлдарды көшіріп жатқан диалог терезесі: оның жолағы бестен екі бөлігіне толған, астында 40%](../../en/widgets/shots/progress-bar.svg)

## Белгілеуде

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

`value` мен `total` мәндерін жұмысты санайтын нәрсеге байлаңыз; екеуінің бірі өзгерген сайын жолақ қайта сызылады.

## Python-да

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

Ағында (thread) орындалатын жұмыс есебін қарапайым өрістерге жазады; оларды `value` ішіне циклде көшіріңіз (таймер немесе жіберілген оқиға арқылы), ешқашан ағынның өзінен емес.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `value` | `0` | Жұмыс қаншалықты алға жылжыды. |
| `total` | `0` | Жұмыс қаншаға дейін барады. `0` немесе одан кіші болса -- ішінде ештеңесі жоқ жұмыс, орындалған деп көрсетіледі. |
| `fraction` | есептеледі | Қаншасы орындалды, 0-ден 1-ге дейін. |
| `percent` | есептеледі | Төменге қарай дөңгелектенген бүтін пайыз: 100 тек аяқталғанда. |

| Стиль қасиеті | Әдепкі | Бұл не |
|---|---|---|
| `chars` | `dos` | Таңбалар: `dos` (`█▒`) немесе `ascii` (`#.`). |
| `::done` бөлігі | виджеттің стилі | Орындалған бөлік, стильдер кестесі оны қалғанынан бөлек бояуы үшін. |

Оның биіктігі әдепкі бойынша бір жол. Өз `tooltip`-і болмаса, тінтуірді оның үстінде ұстағанда қаншасы орындалғаны, қаншаның ішінен және қаншасы қалғаны дәл көрсетіледі.

## Сондай-ақ қараңыз

- [`ProgressBar` кітапхана анықтамалығында](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- Аяқталатын кезін білуге болмайтын жұмыс үшін [Spinner](spinner.md)
- Ағыннан есеп беру туралы [Оқиғалар циклі](../02-event-loop.md)
