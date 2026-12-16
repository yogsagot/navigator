<!-- source: 78e589ee2582 -->
# ProgressBar

Наворе, ки бо пеш рафтани кор пур мешавад: `value` аз `total`, бо аломатҳои ченаки DOS Navigator кашида
мешавад, `█` барои қисми иҷрошуда ва `▒` барои боқимонда. Дарозии он ҳамон қадар аст, ки ҷойгиркунандааш мегӯяд;
фоиз ё шумораи паҳлӯи онро шумо худ менависед.

![Равзанаи гуфтугӯе, ки файлҳоро нусха мекунад, навори он ду панҷяк пур ва дар зераш 40%](../../en/widgets/shots/progress-bar.svg)

## Дар нишонагузорӣ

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

`value` ва `total`-ро ба он чи корро ҳисоб мекунад пайваст кунед; навор ҳар вақте ки яке аз онҳо тағйир ёбад, аз
нав кашида мешавад.

## Дар Python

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

Коре, ки дар ришта иҷро мешавад, ба майдонҳои оддӣ ҳисобот медиҳад; онҳоро дар даври ҳодисаҳо (бо таймер ё
ҳодисаи фиристодашуда) ба `value` нусха кунед, ҳеҷ гоҳ аз худи ришта.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `value` | `0` | Кор то куҷо расидааст. |
| `total` | `0` | Кор то куҷо меравад. `0` ё камтар кори холӣ аст, ки ҳамчун иҷрошуда нишон дода мешавад. |
| `fraction` | ҳисобшаванда | Чӣ қадар иҷро шудааст, аз 0 то 1. |
| `percent` | ҳисобшаванда | Фоизи бутун, ба поён яклухт карда: 100 танҳо вақте ки тамом шуд. |

| Хосияти услуб | Пешфарз | Чист |
|---|---|---|
| `chars` | `dos` | Аломатҳо: `dos` (`█▒`) ё `ascii` (`#.`). |
| Қисми `::done` | услуби виҷет | Қисми иҷрошуда, то ҷадвали услубҳо онро аз боқимонда ҷудо ранг кунад. |

Баландии он ба таври пешфарз як сатр аст. Агар `tooltip`-и худро надошта бошад, нигоҳ доштани муш бар болои он
нишон медиҳад, ки маҳз чӣ қадар иҷро шудааст, аз чӣ қадар ва чӣ боқӣ мондааст.

## Инчунин нигаред

- [`ProgressBar` дар маълумотномаи китобхона](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) барои коре, ки охираш маълум нест
- [Даври ҳодисаҳо](../02-event-loop.md) барои ҳисобот додан аз ришта
