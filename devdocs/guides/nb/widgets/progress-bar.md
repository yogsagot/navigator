<!-- source: 78e589ee2582 -->
# ProgressBar

En stolpe som fylles etter hvert som arbeidet blir gjort: `value` av `total`, tegnet med DOS Navigators
måletegn, `█` for den ferdige delen og `▒` for resten. Den er så lang som den som plasserer den, sier; prosenten eller
en telling ved siden av er det du som skriver.

![En dialogboks som kopierer filer, stolpen to femtedeler full og 40% under den](../../en/widgets/shots/progress-bar.svg)

## I markering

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

Bind `value` og `total` til det som teller arbeidet; stolpen tegnes på nytt hver gang en av dem endres.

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

Arbeid som gjøres på en tråd, rapporterer til vanlige felt; kopier dem inn i `value` på løkken (en timer eller en
postet hendelse), aldri fra selve tråden.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `value` | `0` | Hvor langt arbeidet har kommet. |
| `total` | `0` | Hvor langt det går. `0` eller mindre er arbeid uten noe i, vist som ferdig. |
| `fraction` | beregnet | Hvor mye som er gjort, fra 0 til 1. |
| `percent` | beregnet | Hele prosent, rundet ned: 100 bare når det er ferdig. |

| Stilegenskap | Standard | Hva den er |
|---|---|---|
| `chars` | `dos` | Tegnene: `dos` (`█▒`) eller `ascii` (`#.`). |
| `::done`-delen | widgetens stil | Den ferdige delen, slik at et stilark kan farge den annerledes enn resten. |

Høyden er som standard én rad. Uten et eget `tooltip` viser musen som hviler på den, nøyaktig hvor mye som er gjort,
av hvor mye, og hva som gjenstår.

## Se også

- [`ProgressBar` i bibliotekreferansen](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) for arbeid der slutten ikke kan forutsies
- [Hendelsesløkken](../02-event-loop.md) for rapportering fra en tråd
