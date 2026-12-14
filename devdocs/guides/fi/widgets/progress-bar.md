<!-- source: 78e589ee2582 -->
# ProgressBar

Palkki, joka täyttyy työn edetessä: `value` arvosta `total`, piirrettynä DOS Navigatorin mittarimerkeillä, `█` tehdylle
osalle ja `▒` lopulle. Se on niin pitkä kuin sen sijoittaja sanoo; prosenttiluku tai määrä sen vieressä on sinun
kirjoitettavasi.

![Tiedostoja kopioiva valintaikkuna, jonka palkki on kaksi viidesosaa täynnä ja sen alla 40%](../../en/widgets/shots/progress-bar.svg)

## Merkintäkielellä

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

Sido `value` ja `total` siihen, mikä laskee työtä; palkki piirtyy uudelleen aina, kun kumpi tahansa muuttuu.

## Pythonilla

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

Säikeessä tehty työ raportoi tavallisiin kenttiin; kopioi ne `value`-arvoon silmukassa (ajastimella tai lähetetyllä
tapahtumalla), ei koskaan itse säikeestä.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `value` | `0` | Kuinka pitkälle työ on edennyt. |
| `total` | `0` | Kuinka pitkälle se menee. `0` tai vähemmän on työ, jossa ei ole mitään, ja näytetään valmiina. |
| `fraction` | laskettu | Kuinka paljon on tehty, 0:sta 1:een. |
| `percent` | laskettu | Kokonaiset prosentit alaspäin pyöristettyinä: 100 vasta valmiina. |

| Tyyliominaisuus | Oletus | Mikä se on |
|---|---|---|
| `chars` | `dos` | Merkit: `dos` (`█▒`) tai `ascii` (`#.`). |
| `::done`-osa | widgetin tyyli | Tehty osa, jotta tyylitiedosto voi värittää sen erikseen muusta. |

Sen korkeus on oletuksena yksi rivi. Jos sillä ei ole omaa `tooltip`-arvoa, hiiren pitäminen sen päällä näyttää
tarkalleen, kuinka paljon on tehty, kuinka paljosta ja mitä on jäljellä.

## Katso myös

- [`ProgressBar` kirjastoviitteessä](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) työlle, jonka loppua ei voi tietää
- [Tapahtumasilmukka](../02-event-loop.md) säikeestä raportoimiseen
