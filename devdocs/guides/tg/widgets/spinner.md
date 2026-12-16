<!-- source: b45439e2b546 -->
# Spinner

Як ҳуҷайра, ки ҳангоми идомаи кор давр мезанад: барои коре, ки анҷомашро гуфтан мумкин нест, то қуттие, ки *Хондани файл* мегӯяд, ба барномаи овезон монанд набошад. Он худ ба худ, ҳар `interval` миллисония, то он даме ки дар экран аст, пеш меравад.

![Қуттие, ки файлро мехонад, бо спиннере, ки дар паҳлӯи паёми он давр мезанад](../../en/widgets/shots/spinner.svg)

## Дар нишонагузорӣ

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

## Дар Python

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

Он ҳангоми васл шудан давр заданро оғоз мекунад ва ҳангоми хориҷ шудан бозмеистад: ҳеҷ чизро дастӣ оғоз ё қатъ кардан лозим нест. Барои бозистонданаш `interval`-ро ба `0` гузоред ё пас аз анҷоми кор онро пинҳон кунед (`visible`).

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `interval` | `100` | Миллисонияҳо байни кадрҳо; `0` ё камтар онро бозмедорад. |
| `frame` | `0` | Кадом кадр нишон дода мешавад; он то абад боло мешуморад, ҳуҷайра онро аз рӯи модули дарозии маҷмӯъ нишон медиҳад. |

| Хосияти услуб | Пешфарз | Чист |
|---|---|---|
| `frames` | `auto` | Аломатҳое, ки он аз онҳо давр мезанад: `auto` ва `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) ё `ascii`. |

Қиматҳои худи он пас аз сохтан таъин карда мешаванд (`spinner.interval = 0`), на ҳамчун аргументҳои калидӣ дода мешаванд.

## Инчунин нигаред

- [`Spinner` дар маълумотномаи китобхона](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) барои коре, ки дарозиаш маълум аст
- [Timer](timer.md), ки бо ҳамон соат кор мекунад
