<!-- source: 2693d2f09389 -->
# Timer

Näkymätön widget, joka nostaa `TimerEvent`-tapahtuman `interval` millisekunnin välein sen widgetin käsiteltäväksi
nimellä `on_timer`, jonka sisällä se on. Se ei piirrä mitään eikä vie tilaa: laita se puuhun, niin se tikittää
niin kauan kuin se on liitettynä.

![Valintaikkuna, joka kertoo sulkeutuvansa 10 sekunnissa; sen tekstiä pitää ajan tasalla ajastin](../../en/widgets/shots/timer.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

Ajastin muuttaa ominaisuutta, ja siihen sidottu teksti seuraa. Merkintäkielen `on_timer:`-rivi on lause, joka
suoritetaan jokaisella tikityksellä; nimetäksesi sen sijaan metodin anna ajastimelle `id` ja kirjoita
`on_<id>_timer` käsin kirjoitettuun puoliskoon.

## Pythonilla

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` kulkee ajastimesta ulospäin kuten mikä tahansa lähetetty tapahtuma, joten lähin widget, jolla on
`on_timer`, saa sen; palauta `True` kertoaksesi, että se on käsitelty. Tikitys toimitetaan tapahtumajonon kautta,
joten käsittelijä suoritetaan erässä kuten näppäimenkin, ja sen muuttama piirretään seuraavassa ruudussa.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `interval` | `1000` | Millisekuntia tapahtumien välillä. `0` tai vähemmän pysäyttää sen; muutos aloittaa laskennan alusta. |

| Tapahtuma | Käsittelijä | Sisältää |
|---|---|---|
| `TimerEvent` | `on_timer` | Ei mitään. |

Se laskee vain liitettynä: siitä, kun se liittyy elävään puuhun, tai ennen käynnistystä liitetyn puun tapauksessa
siitä, kun sovellus käynnistyy, siihen asti, kun se poistetaan. Takaisin laittaminen aloittaa uuden laskennan. Sen
kello on sovelluksen `call_every`; käytä sitä suoraan toistoon, joka ei tarvitse widgetiä.

## Katso myös

- [`Timer` kirjastoviitteessä](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), joka pyörii samalla kellolla
- [Tapahtumat, komennot ja näppäimet](../05-events-commands-keys.md) siitä, miten lähetetty tapahtuma kulkee
