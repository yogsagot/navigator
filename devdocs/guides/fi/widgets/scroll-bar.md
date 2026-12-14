<!-- source: ced21dbcbf18 -->
# ScrollBar

Palkki, jonka kummassakin päässä on nuoli ja jonka liuku näyttää, missä kohdassa näkymä on jossakin itseään
pidemmässä: Turbo Visionin `TScrollBar`. Se on hiirtä varten eikä koskaan ota näppäimistöä; näppäimet ovat sen
vieressä olevalla näkymällä. [ListViewer](list-viewer.md)-luettelossa on jo sellainen; tämä sivu on omaa näkymää
varten.

![Pystysuora ja vaakasuora vierityspalkki valintaikkunassa](../../en/widgets/shots/scroll-bar.svg)

## Merkintäkielellä

**Vierityspalkki lähettää tapahtuman sen sijaan, että liikkuisi itse.** Napsautus, vetäminen tai rulla nostaa
`ScrollEvent`-tapahtuman, joka sisältää pyydetyn arvon; omistaja päättää ja siirtää palkkia (ja sen näkymää)
asettamalla `value`-arvon:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

Sidottu `value` (`value: parent.top`) on tavallinen muoto: käsittelijä siirtää sen sijaan sitä, mihin arvo on sidottu.

## Pythonilla

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` pyytää saman koodista: se lähettää tapahtuman eikä siirrä mitään.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` tai `horizontal`. |
| `value` | `0` | Mistä näkymä alkaa, 0:sta `maximum`-arvoon. |
| `maximum` | `0` | Suurin `value`. Nolla: ei mitään vieritettävää, täysi ura eikä liukua. |
| `page` | `1` | Kuinka pitkälle napsautus uraan siirtää ja kuinka pitkäksi liuku piirretään. |
| `step` | `1` | Kuinka pitkälle napsautus nuoleen siirtää. |

| Tyyliominaisuus | Oletus | Mikä se on |
|---|---|---|
| `chars` | päätteen omat | Mistä merkeistä nuolet, ura ja liuku piirretään. |

Sen osat ovat `arrow` ja `thumb`, jotta tyylitiedosto voi värittää ne urasta erikseen.

## Tapahtumat ja hiiri

| Tapahtuma | Sisältää | Milloin |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: mihin käyttäjä pyysi siirtymään | Napsautus, liu'un vetäminen, rulla |

- Painallus nuoleen siirtää `step`-askeleen verran, uraan `page`-arvon verran, ja kumpikin toistuu, kun painiketta
  pidetään painetun osan päällä.
- Painallus liukuun vetää sitä: palkki ottaa hiiren itselleen, kunnes painike vapautetaan.
- Rulla siirtää kolme askelta pykälältä.

## Katso myös

- [`ScrollBar` kirjastoviitteessä](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Tapahtumat, komennot ja näppäimet](../05-events-commands-keys.md)
