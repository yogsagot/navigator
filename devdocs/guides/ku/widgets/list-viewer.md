<!-- source: 5b7e60cc24ee -->
# ListViewer

Lîsteyeke ku digere, bi nîşankerekê, di hundirê çarçoveyeke xwe de: `TListViewer`-a Turbo Vision-ê. Ew rêzên xwe bi
xwe xêz dike, ji ber vê yekê rêzek her nirxek dikare be, qet ne widgetek; gava lîste ji rêzên wê dirêjtir be, barika
gerandinê li ser çarçoveya rastê xuya dibe. [TreeView](tree-view.md), [FileList](file-list.md) û
[HistoryList](history-list.md) lîsteyên bi vî rengî ne.

![Lîsteyeke şemayên rengan di diyalogekê de, nîşanker li ser "nord"](../../en/widgets/shots/list-viewer.svg)

## Di nîşankirinê de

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

Di diyalogekê de lîste bê çarçoveya xwe ye (`framed: False`), wekî ya DOS Navigator-ê bû: çarçoveya diyalogê bes e,
û barika gerandinê stûna dawî digire. `items` û `cursor` bi nirxeke destpêkê tên dayîn, qet nayên girêdan: lîste
nîşankerê bi xwe dibe, û lîsteyek tê guhertin bi lîsteyeke nû, ne di cihê xwe de, da ku wekî guhertî were hesibandin
(`schemes.items = [*schemes.items, "ember"]`).

## Di Python-ê de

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

`selected` hêmana di bin nîşankerê de ye (`schemes.selected == "nord"`), an di lîsteyeke vala de `None`.

Rêzek çi dibêje, sernavên çarçoveyê û Enter çi tê wateyê metodên ji bo override kirinê ne:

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

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `items` | `[]` | Tiştê ku tê lîstekirin. Bi nirxeke destpêkê tê dayîn, qet nayê girêdan; ji bo guhertinê wê bi yeke nû biguherîne. |
| `cursor` | `0` | Rêza ku nîşanker li ser e. Bi nirxeke destpêkê tê dayîn, qet nayê girêdan. |
| `scroll` | `0` | Rêza yekem a xuya; ew bi xwe li dû nîşankerê diçe. |
| `header` | `0` | Rêzên ku li bin çarçoveya jorîn tên hiştin, ji bo sernavên stûnan. |
| `framed` | `True` | Gelo lîste çarçoveya xwe xêz dike; ger neçalak be, barika gerandinê stûna dawî digire. |
| `tooltips` | `[]` | Ji bo her hêmanê şîretek, bi rêza hêmanan. |
| `page_keys` | `True` | Gelo PgUp û PgDn lîsteyê rûpel bi rûpel digerînin; ger neçalak be, ew ber bi derve ve derbas dibin (bo tab-view-ekê). |
| `error` | `None` | Peyamek ku li şûna rêzan tê nîşandan. |

Rêza nîşankerê tenê dema ku lîste klavyeyê digire xuya dibe.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Up, Down | Rêza berê an ya din |
| PgUp, PgDn | Rûpelek ber bi jor an jêr |
| Home, End | Rêza yekem an ya dawî |
| Enter | `choose()`: tiştekî nake, heta ku subclass-ek nebêje |

Tikandinek nîşankerê dibe û bişkojka mişkê ya pêlkirî wê dikişîne, li derveyî keviyan digerîne; du tikandin `choose()` e; teker
sê rêzan digerîne.

## Binêre jî

- [`ListViewer` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
