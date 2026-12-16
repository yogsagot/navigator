<!-- source: 78e589ee2582 -->
# ProgressBar

Паласа, якая запаўняецца па меры выканання працы: `value` з `total`, намаляваная сімваламі індыкатара DOS Navigator — `█` для зробленай часткі і `▒` для астатняга. Яна такой даўжыні, якую скажа той, хто яе размяшчае; працэнты або лічыльнік побач з ёй пішаце вы самі.

![Дыялог капіравання файлаў: паласа запоўнена на дзве пятыя, пад ёй 40%](../../en/widgets/shots/progress-bar.svg)

## У разметцы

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

Прывяжыце `value` і `total` да таго, што лічыць працу; паласа перамалёўваецца, калі змяняецца любое з іх.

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

Праца ў патоку паведамляе пра ход у звычайныя палі; капіруйце іх у `value` у цыкле падзей (таймерам або адпраўленай падзеяй), ніколі не з самога патоку.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `value` | `0` | Колькі працы зроблена. |
| `total` | `0` | Колькі ўсяго працы. `0` або менш — праца, у якой нічога няма; паказваецца як выкананая. |
| `fraction` | вылічальнае | Якая доля зроблена, ад 0 да 1. |
| `percent` | вылічальнае | Цэлыя працэнты, акругленыя ўніз: 100 толькі пасля завяршэння. |

| Уласцівасць стылю | Па змаўчанні | Што гэта |
|---|---|---|
| `chars` | `dos` | Сімвалы: `dos` (`█▒`) або `ascii` (`#.`). |
| частка `::done` | стыль віджэта | Зробленая частка, каб табліца стыляў магла афарбаваць яе асобна ад астатняга. |

Яе вышыня па змаўчанні — адзін радок. Калі ўласнага `tooltip` няма, паказальнік мышы, затрыманы на ёй, паказвае, колькі дакладна зроблена, з якой колькасці і колькі засталося.

## Глядзіце таксама

- [`ProgressBar` у даведніку па бібліятэцы](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) — для працы, канец якой нельга прадказаць
- [Цыкл падзей](../02-event-loop.md) — пра паведамленні з патоку
