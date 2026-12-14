<!-- source: 2c764be8188a -->
# TabStrip

Välilehtien rivi, yksi välilehti asiakirjaa kohden, kussakin oma sulkemismerkki: se, mitä muokkainikkuna näyttää
tekstinsä yläpuolella. Toisin kuin [TabView](tab-view.md), se ei omista sivuja. Se sisältää tekstit ja kertoo
tapahtumina, mitä hiiri pyysi; ikkuna, jossa se on, vaihtaa, sulkee ja järjestää asiakirjansa uudelleen.

![Ikkuna, jossa on kolmen välilehden rivi, toinen merkittynä tallentamattomaksi](../../en/widgets/shots/tab-strip.svg)

## Merkintäkielellä

`items` on `TabItem`-olioiden monikko, joka asetetaan Pythonista; merkintä sijoittaa rivin ja käsittelee sen
tapahtumat.

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## Pythonilla

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `items` | `()` | Välilehdet vasemmalta oikealle `TabItem`-olioina. Korvaa monikko muuttaaksesi sitä. |
| `current` | `-1` | Nykyisen välilehden indeksi; `-1`, jos sellaista ei ole. |
| `first` | `0` | Ensimmäinen näkyvä välilehti, kun rivi on leveyttään pidempi. |

`TabItem` on `caption`, `marked` (tallentamaton: `☼` nimen edessä) ja `tooltip`.

Osat: `::tab` (`:selected` nykyisessä), `::close`, `::mark`, `::arrow`.

| Metodi | Mitä se tekee |
|---|---|
| `reveal(index)` | Vierittää niin, että välilehti *index* on näkyvissä |
| `scroll(delta)` | Siirtää riviä *delta* välilehteä |
| `tab_at(x)` | Sarakkeen *x* kohdalla oleva välilehti |

## Tapahtumat

| Tapahtuma | Milloin | Käsittelijä |
|---|---|---|
| `TabSelected(index)` | Välilehteä painetaan | `on_tab_selected` |
| `TabClosing(index)` | Sen `×`-merkkiä napsautetaan | `on_tab_closing` |
| `TabMoved(old, new)` | Pidettyä välilehteä vedetään naapurin puolivälin ohi | `on_tab_moved` |

Napsautus hiiren oikealla avaa valikon, jossa ovat *Sulje*, *Sulje kaikki* ja *Sulje kaikki paitsi tämä*; ne pyytävät
komentoja `CloseTab`, `CloseAllTabs` ja `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) riviltä ulospäin:
ikkuna käsittelee ne. Rulla ja nuolet vierittävät riviä, joka on leveyttään pidempi.

## Katso myös

- [`TabStrip` kirjastoviitteessä](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Tapahtumat, komennot ja näppäimet](../05-events-commands-keys.md)
