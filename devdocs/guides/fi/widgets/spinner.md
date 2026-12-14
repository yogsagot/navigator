<!-- source: b45439e2b546 -->
# Spinner

Yksi solu, joka pyörii työn edetessä: työlle, jonka loppua ei voi tietää, jotta *Reading file* -viestiä näyttävä
ruutu ei näyttäisi jumittuneelta ohjelmalta. Se etenee itsestään `interval` millisekunnin välein niin kauan kuin se on
näytöllä.

![Tiedostoa lukeva ruutu, viestin vieressä pyörivä spinner](../../en/widgets/shots/spinner.svg)

## Merkintäkielellä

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

## Pythonilla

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

Se alkaa pyöriä, kun se liitetään, ja pysähtyy, kun se poistetaan: mitään ei tarvitse käynnistää tai pysäyttää käsin.
Aseta `interval` arvoon `0` pysäyttääksesi sen paikalleen, tai piilota se (`visible`), kun työ on tehty.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `interval` | `100` | Millisekunnit ruutujen välillä; `0` tai vähemmän pysäyttää sen paikalleen. |
| `frame` | `0` | Mikä ruutu on näkyvissä; se kasvaa loputtomiin, ja solu näyttää sen joukon pituuden modulona. |

| Tyyliominaisuus | Oletus | Mikä se on |
|---|---|---|
| `frames` | `auto` | Merkit, joiden läpi se pyörii: `auto` ja `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) tai `ascii`. |

Sen omat arvot asetetaan luonnin jälkeen (`spinner.interval = 0`), niitä ei anneta avainsana-argumentteina.

## Katso myös

- [`Spinner` kirjastoviitteessä](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) työlle, jonka pituus tiedetään
- [Timer](timer.md), joka käy samalla kellolla
