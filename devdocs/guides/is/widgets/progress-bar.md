<!-- source: 78e589ee2582 -->
# ProgressBar

Stika sem fyllist eftir því sem verkinu miðar: `value` af `total`, teiknuð með mælistöfum DOS Navigator, `█` fyrir
þann hluta sem er búinn og `▒` fyrir afganginn. Hún er jafnlöng og sá sem staðsetur hana segir; hlutfallið eða
talninguna við hlið hennar skrifar þú sjálfur.

![Svargluggi sem afritar skrár, stikan tveir fimmtu fullir og 40% undir henni](../../en/widgets/shots/progress-bar.svg)

## Í ívafi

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

Bindu `value` og `total` við það sem telur verkið; stikan endurteiknast í hvert sinn sem annað hvort breytist.

## Í Python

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

Verk sem unnið er á þræði skilar framvindu í venjulega reiti; afritaðu þá yfir í `value` á lykkjunni (með tímastilli
eða sendum atburði), aldrei úr þræðinum sjálfum.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `value` | `0` | Hve langt verkinu hefur miðað. |
| `total` | `0` | Hve langt það nær. `0` eða minna er verk sem ekkert er í, sýnt sem lokið. |
| `fraction` | reiknað | Hve mikið er búið, frá 0 til 1. |
| `percent` | reiknað | Heil prósenta, námunduð niður: 100 aðeins þegar verkinu er lokið. |

| Stíleiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `chars` | `dos` | Stafirnir: `dos` (`█▒`) eða `ascii` (`#.`). |
| `::done` hluti | stíll viðmótshlutans | Hlutinn sem er búinn, svo að stílblað geti litað hann sér frá afganginum. |

Hæð hennar er sjálfgefið ein röð. Án eigin `tooltip` sýnir hún, þegar músin hvílir á henni, nákvæmlega hve mikið er
búið, af hve miklu og hvað er eftir.

## Sjá einnig

- [`ProgressBar` í uppflettiriti forritasafns](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) fyrir verk þar sem ekki er hægt að sjá endinn fyrir
- [Atburðalykkjan](../02-event-loop.md) til að skila framvindu úr þræði
