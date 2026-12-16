<!-- source: b45439e2b546 -->
# Spinner

Einn reitur sem snýst meðan unnið er: fyrir vinnu þar sem ekki er hægt að segja til um lokin, svo að kassi sem segir
*Reading file* líti ekki út eins og forrit sem hefur frosið. Hann færist áfram sjálfur, á `interval` millisekúndna
fresti, meðan hann er á skjánum.

![Kassi sem les skrá, snúningsvísir snýst við hlið skilaboðanna](../../en/widgets/shots/spinner.svg)

## Í ívafi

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

## Í Python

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

Hann byrjar að snúast þegar hann er tengdur (mounted) og hættir þegar hann er fjarlægður: ekkert þarf að ræsa eða
stöðva í höndunum. Settu `interval` á `0` til að láta hann standa kyrran, eða feldu hann (`visible`) þegar vinnunni er
lokið.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `interval` | `100` | Millisekúndur milli ramma; `0` eða minna lætur hann standa kyrran. |
| `frame` | `0` | Hvaða rammi er sýndur; hann telur upp endalaust, reiturinn sýnir hann að mát lengdar mengisins. |

| Stíleiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `frames` | `auto` | Stafirnir sem hann snýst í gegnum: `auto` og `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) eða `ascii`. |

Eigin gildum hans er úthlutað eftir smíðina (`spinner.interval = 0`), þau eru ekki gefin sem lykilorðsrök.

## Sjá einnig

- [`Spinner` í uppflettiriti forritasafns](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) fyrir vinnu þar sem lengdin er þekkt
- [Timer](timer.md), sem gengur á sömu klukku
