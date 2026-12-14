<!-- source: 4c2eabd8dc21 -->
# Toast

Ohimenevä sana: pieni kehystetty ruutu, joka kertoo jonkin tapahtuneen, taustalla ollut kopiointi valmistui, ja
katoaa itsestään muutaman sekunnin kuluttua tai napsautuksesta. Se ei koskaan ota näppäimistöä eikä odota vastausta;
sitä varten käytä [Dialog](dialog.md)-valintaikkunaa.

![Toast-ilmoitus otsikolla Copy, joka kertoo 12 files copied, näytön oikeassa alakulmassa](../../en/widgets/shots/toast.svg)

## Merkintäkielellä

Ilmoitus tehdään, kun jotain tapahtuu, joten se nostetaan esiin käsittelijästä eikä sitä esitellä. Ikkuna voi silti
antaa sille oman paikan:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` pitää esitellyn ilmoituksen pysyvästi. Itsestään kadonnut ilmoitus poistettaisiin puusta, eikä
merkinnällä olisi seuraavalla kerralla mitään näytettävää.

## Pythonilla

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

Lisää se widgetiin, jonka päällä se näkyy, yleensä juureen: `app.root.add(toast)`. Sen korkeus ja leveys sidotaan,
ei sijoiteta, tai juuren asettelu tekee siitä näytön kokoisen; sido myös `x` ja `y`, jotta se pysyy nurkassa koon
muuttuessa. Se laskee `seconds`-sekuntinsa liittämisestään alkaen ja poistaa itsensä, kun ne kuluvat tai sitä
napsautetaan; anna `gone`-ominaisuudelle kutsuttava, niin kuulet siitä ja voit tiivistää ilmoituspinon:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` poistaa ilmoituksen heti.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `text` | `""` | Mitä se sanoo, yhdellä rivillä. |
| `title` | `""` | Yläreunassa, kuten ikkunan otsikko. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Kuinka kauan se pysyy esillä; `0.0` tai vähemmän napsautukseen asti. Liukuluku: `seconds=0` torjutaan. |
| `natural_width` | laskettu | Kuinka leveä se haluaisi olla: teksti välilyönnin ja kehyksen kera kummallakin puolella, tai otsikon tarvitsema tila. |
| `gone` | `None` | Kutsutaan ilmoituksella, kun se on kadonnut. |

Sen korkeus on 3 riviä. Napsautus hiiren vasemmalla painikkeella sulkee sen. Sen värit ovat tyylitiedoston
`Toast`-säännön, Navigatorin teemoissa työkaluvihjeen värit.

## Katso myös

- [`Toast` kirjastoviitteessä](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), toinen itsestään tuleva ja menevä ruutu
- [Dialog](dialog.md) viestille, joka odottaa vastausta
