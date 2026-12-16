<!-- source: 5b7e60cc24ee -->
# ListViewer

Öz çarçuwasynyň içinde kursorly aýlanýan sanaw: Turbo Vision-yň `TListViewer`-i. Ol öz setirlerini özi çyzýar,
şonuň üçin setir islendik baha bolup biler, hiç haçan widjet däl; sanaw öz setirlerinden uzyn bolanda sag çarçuwada
aýlaýyş zolagy peýda bolýar. [TreeView](tree-view.md), [FileList](file-list.md) we [HistoryList](history-list.md) şu
görnüşdäki sanawlardyr.

![Dialog penjiresinde reňk shemalarynyň sanawy, kursor "nord"-da](../../en/widgets/shots/list-viewer.svg)

## Belgilemede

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

Dialog penjiresinde sanaw öz çarçuwasyz (`framed: False`) bolýar, DOS Navigator-daky ýaly: dialog penjiresiniň
çarçuwasy ýeterlik, aýlaýyş zolagy bolsa soňky sütüni alýar. `items` we `cursor`-a başlangyç baha berilýär, hiç haçan
baglanmaýar: sanaw kursory özi süýşürýär, sanaw bolsa üýtgän hasaplanmagy üçin ýerinde üýtgedilmän, çalşyrylýar
(`schemes.items = [*schemes.items, "ember"]`).

## Python-da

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

`selected` kursoryň astyndaky element (`schemes.selected == "nord"`), boş sanawda bolsa `None`.

Setiriň näme diýýändigi, çarçuwanyň ýazgylary we Enter-iň näme aňladýandygy gaýtadan kesgitlenýän metodlardyr:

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

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `items` | `[]` | Sanawlanýan zat. Başlangyç baha berilýär, hiç haçan baglanmaýar; üýtgetmek üçin ony çalşyryň. |
| `cursor` | `0` | Kursoryň duran setiri. Başlangyç baha berilýär, hiç haçan baglanmaýar. |
| `scroll` | `0` | Görkezilýän birinji setir; ol kursoryň yzyndan özi gidýär. |
| `header` | `0` | Sütün sözbaşylary üçin ýokarky çarçuwanyň aşagynda saklanýan setirler. |
| `framed` | `True` | Sanawyň öz çarçuwasyny çyzýandygy; öçük bolsa, aýlaýyş zolagy soňky sütüni alýar. |
| `tooltips` | `[]` | Elementleriň tertibinde, her element üçin bir maslahat. |
| `page_keys` | `True` | PgUp we PgDn-iň sanawy sahypa-sahypa aýlaýandygy; öçük bolsa, olar daşaryk geçýär (bölümli görnüşe). |
| `error` | `None` | Setirleriň ýerine görkezilýän habar. |

Kursor setiri diňe sanawda klawiatura bar wagty görünýär.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Up, Down | Öňki ýa-da indiki setir |
| PgUp, PgDn | Bir sahypa ýokary ýa-da aşak |
| Home, End | Birinji ýa-da soňky setir |
| Enter | `choose()`: kiçi klas başga zat diýýänçä hiç zat |

Basmak kursory süýşürýär, basylyp saklanan düwme ony süýräp, gyralardan geçende aýlaýar; iki gezek basmak
`choose()`-dyr; syçanyň tigirjigi üç setir aýlaýar.

## Şeýle hem serediň

- [`ListViewer` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
