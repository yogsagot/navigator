<!-- source: 78e589ee2582 -->
# ProgressBar

Një shirit që mbushet ndërsa puna kryhet: `value` nga `total`, i vizatuar me karakteret e matësit të DOS Navigator,
`█` për pjesën e kryer dhe `▒` për pjesën tjetër. Është aq i gjatë sa thotë ai që e vendos; përqindjen ose një numërim
pranë tij e shkruani ju.

![Një kuti dialogu që kopjon skedarë, shiriti i saj dy të pestat plot dhe 40% poshtë tij](../../en/widgets/shots/progress-bar.svg)

## Në shënjim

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

Lidhini `value` dhe `total` me atë që numëron punën; shiriti rivizatohet sa herë që ndryshon njëri prej tyre.

## Në Python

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

Puna e kryer në një fill raporton në fusha të thjeshta; kopjojini ato në `value` në ciklin e ngjarjeve (me një kohëmatës
ose një ngjarje të dërguar), kurrë nga vetë filli.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `value` | `0` | Sa ka përparuar puna. |
| `total` | `0` | Deri ku shkon. `0` ose më pak është punë pa asgjë brenda, e treguar si e kryer. |
| `fraction` | e llogaritur | Sa është kryer, nga 0 deri në 1. |
| `percent` | e llogaritur | Përqindja e plotë, e rrumbullakosur poshtë: 100 vetëm kur ka mbaruar. |

| Vetia e stilit | Parazgjedhja | Çfarë është |
|---|---|---|
| `chars` | `dos` | Karakteret: `dos` (`█▒`) ose `ascii` (`#.`). |
| pjesa `::done` | stili i widget-it | Pjesa e kryer, që një fletë stili ta ngjyrosë veçmas nga pjesa tjetër. |

Lartësia e tij si parazgjedhje është një rresht. Pa një `tooltip` të vetin, mbajtja e miut mbi të tregon saktësisht
sa është kryer, nga sa, dhe çfarë mbetet.

## Shihni edhe

- [`ProgressBar` në referencën e bibliotekës](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) për punë fundi i së cilës nuk mund të dihet
- [Cikli i ngjarjeve](../02-event-loop.md) për raportimin nga një fill
