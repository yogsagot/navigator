<!-- source: 78e589ee2582 -->
# ProgressBar

En bjælke, der fyldes, efterhånden som arbejdet bliver gjort: `value` ud af `total`, tegnet med DOS Navigators
måletegn, `█` for den færdige del og `▒` for resten. Den er så lang, som det, der placerer den, siger; procenttallet
eller en optælling ved siden af er dit at skrive.

![En dialogboks, der kopierer filer, med bjælken to femtedele fuld og 40% under den](../../en/widgets/shots/progress-bar.svg)

## I markup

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

Bind `value` og `total` til det, der tæller arbejdet; bjælken gentegnes, hver gang en af dem ændres.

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

Arbejde, der udføres i en tråd, rapporterer i almindelige felter; kopiér dem over i `value` i løkken (en timer eller
en postet hændelse), aldrig fra selve tråden.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `value` | `0` | Hvor langt arbejdet er nået. |
| `total` | `0` | Hvor langt det går. `0` eller mindre er arbejde uden indhold, vist som færdigt. |
| `fraction` | beregnet | Hvor meget der er færdigt, fra 0 til 1. |
| `percent` | beregnet | Hele procent, rundet ned: 100 kun, når det er færdigt. |

| Stilegenskab | Standard | Hvad den er |
|---|---|---|
| `chars` | `dos` | Tegnene: `dos` (`█▒`) eller `ascii` (`#.`). |
| `::done`-del | widgettens stil | Den færdige del, så et stylesheet kan farve den anderledes end resten. |

Dens højde er som standard én række. Uden sit eget `tooltip` viser den, når musen hviler på den, præcis hvor meget der
er færdigt, ud af hvor meget, og hvad der er tilbage.

## Se også

- [`ProgressBar` i biblioteksreferencen](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) til arbejde, hvis afslutning ikke kan forudsiges
- [Hændelsesløkken](../02-event-loop.md) om at rapportere fra en tråd
