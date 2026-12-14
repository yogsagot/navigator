<!-- source: 5b7e60cc24ee -->
# ListViewer

Vierittyvä luettelo kohdistimineen, omassa kehyksessään: Turbo Visionin `TListViewer`. Se piirtää rivinsä itse, joten
rivi on mikä tahansa arvo, ei koskaan widget; vierityspalkki ilmestyy oikeaan kehykseen, kun luettelo on pidempi kuin
sen rivit. [TreeView](tree-view.md), [FileList](file-list.md) ja [HistoryList](history-list.md) ovat tällaisia
luetteloita.

![Väriteemojen luettelo valintaikkunassa, kohdistin kohdassa "nord"](../../en/widgets/shots/list-viewer.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

Valintaikkunassa luettelo on ilman omaa kehystään (`framed: False`), kuten DOS Navigatorissa: valintaikkunan kehys
riittää, ja vierityspalkki vie viimeisen sarakkeen. `items` ja `cursor` alustetaan, niitä ei koskaan sidota: luettelo
siirtää kohdistinta itse, ja luettelo korvataan eikä muuteta paikallaan, jotta se lasketaan muuttuneeksi
(`schemes.items = [*schemes.items, "ember"]`).

## Pythonilla

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` on kohdistimen alla oleva kohta (`schemes.selected == "nord"`), tai `None` tyhjässä luettelossa.

Se, mitä rivillä lukee, kehyksen tekstit ja Enterin merkitys ovat korvattavia metodeja:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `items` | `[]` | Mitä luetellaan. Alustetaan, ei koskaan sidota; korvaa se muuttaaksesi sitä. |
| `cursor` | `0` | Rivi, jolla kohdistin on. Alustetaan, ei koskaan sidota. |
| `scroll` | `0` | Ensimmäinen näytettävä rivi; se seuraa kohdistinta itsestään. |
| `header` | `0` | Yläkehyksen alle varatut rivit sarakeotsikoille. |
| `framed` | `True` | Piirtääkö luettelo oman kehyksensä; pois päältä vierityspalkki vie viimeisen sarakkeen. |
| `tooltips` | `[]` | Työkaluvihje kohtaa kohden, kohtien järjestyksessä. |
| `page_keys` | `True` | Selaavatko PgUp ja PgDn luetteloa sivun kerrallaan; pois päältä ne välittyvät ulospäin (välilehtinäkymälle). |
| `error` | `None` | Viesti, joka näytetään rivien sijaan. |

Kohdistinrivi näkyy vain, kun luettelolla on näppäimistö.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Up, Down | Edellinen tai seuraava rivi |
| PgUp, PgDn | Sivu ylös tai alas |
| Home, End | Ensimmäinen tai viimeinen rivi |
| Enter | `choose()`: ei mitään, ennen kuin aliluokka määrää |

Napsautus siirtää kohdistinta ja pohjassa pidetty painike vetää sitä vierittäen reunojen yli; kaksoisnapsautus on
`choose()`; rulla vierittää kolme riviä.

## Katso myös

- [`ListViewer` kirjastoviitteessä](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
