<!-- source: 3fe14bd186e9 -->
# TabView

Sivuja välilehtirivin takana, yksi sivu kerrallaan näkyvissä: valintaikkuna, joka sisältää useita asetusryhmiä.
Jokainen lapsi on sivu, ja sen välilehden tekstinä on sivun `title`. `TabPage` on sivu, joka ei ole mitään muuta:
otsikoitu säilö, jonka ohjausobjektit säilyttävät valintaikkunan tunnisteet.

![Valintaikkuna, jossa on kolme välilehteä, General-sivu näkyvissä](../../en/widgets/shots/tab-view.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Sivun ensimmäinen rivi on välilehtien perusviiva: asettele sen ohjausobjektit riviltä `y: 1` tai alempaa, kuten
valintaikkunassa, jonka ensimmäinen rivi on sen kehys. Jokainen tunniste kuuluu valintaikkunalle riippumatta siitä,
millä sivulla se on (`dialog.temp.value`).

## Pythonilla

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Mikä tahansa widget voi olla sivu: oma komponentti, jolla on `title`-ominaisuus, toimii yhtä hyvin kuin `TabPage`.
Vaihda sivua kutsulla `tabs.select(index)`, ei koskaan asettamalla `current`-arvoa: `select` myös piilottaa muut ja
siirtää näppäimistön.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `current` | `0` | Näytettävän sivun indeksi. Vaihda se `select()`-metodilla. |
| `side` | `"top"` | `top`: laatikoidut välilehdet sivun yllä; `left`: välilehtien sarake sen vieressä; `simple`: pelkät tekstit viivan yllä. |
| `tooltips` | `[]` | Kunkin välilehden työkaluvihje, sivujen tahdissa. |
| `joins_frame` | `False` | Ovatko rivin päät vanhemman kehyksellä ja liittyvätkö ne siihen T-liitoksin. |
| `TabPage.title` | `""` | Sivun välilehden teksti. |

Tyyliominaisuudet: `border` (`single`) välilehdille ja perusviivalle; osat `::tab`, `::selected`, `::arrow` ja
`::current`.

| Metodi | Mitä se tekee |
|---|---|
| `select(index)` | Näyttää vain sivun *index* ja antaa sille näppäimistön |
| `pages` | Sivut välilehtijärjestyksessä |
| `page_of(widget)` | Sivu, jolla widget on |

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Seuraava tai edellinen sivu mistä tahansa sivulta (myös Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Sama, ellei näppäimistön omaava ohjausobjekti ota niitä |
| Left, Right, Home, End | Kun näppäimistö on välilehtirivillä: toinen välilehti |
| Tab | Välilehtiriviltä sivulle, siihen kohtaan, jossa näppäimistö viimeksi siellä oli |

Välilehtirivi on valintaikkunan Tab-järjestyksessä viimeisenä, painikkeiden jälkeen. Napsautus välilehteen valitsee
sen; välilehdet, jotka eivät mahdu, vierittyvät merkkien `←` ja `→` välissä.

## Katso myös

- [`TabView` kirjastoviitteessä](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` kirjastoviitteessä](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
