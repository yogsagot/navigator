<!-- source: 78e589ee2582 -->
# ProgressBar

En stapel som fylls allteftersom arbetet blir gjort: `value` av `total`, ritad med DOS Navigators mätartecken, `█` för
den gjorda delen och `▒` för resten. Den är så lång som den som placerar den säger; procenttalet eller en räkning
bredvid den skriver du själv.

![En dialogruta som kopierar filer, dess stapel fylld till två femtedelar och 40% under den](../../en/widgets/shots/progress-bar.svg)

## I märkspråket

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

Bind `value` och `total` till det som räknar arbetet; stapeln ritas om när någon av dem ändras.

## I Python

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

Arbete som görs på en tråd rapporterar till vanliga fält; kopiera dem till `value` på loopen (en timer eller en
postad händelse), aldrig från själva tråden.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `value` | `0` | Hur långt arbetet har kommit. |
| `total` | `0` | Hur långt det går. `0` eller mindre är arbete utan innehåll, som visas som klart. |
| `fraction` | beräknat | Hur mycket som är gjort, från 0 till 1. |
| `percent` | beräknat | Hela procent, avrundat nedåt: 100 bara när det är klart. |

| Stilegenskap | Standard | Vad det är |
|---|---|---|
| `chars` | `dos` | Tecknen: `dos` (`█▒`) eller `ascii` (`#.`). |
| Delen `::done` | widgetens stil | Den gjorda delen, så att en formatmall kan färga den skild från resten. |

Dess höjd är som standard en rad. Utan ett eget `tooltip` visar musen vilande på den exakt hur mycket som är gjort,
av hur mycket, och vad som är kvar.

## Se även

- [`ProgressBar` i biblioteksreferensen](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) för arbete vars slut inte går att förutse
- [Händelseloopen](../02-event-loop.md) för att rapportera från en tråd
