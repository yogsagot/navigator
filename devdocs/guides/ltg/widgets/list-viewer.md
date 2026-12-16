<!-- source: 5b7e60cc24ee -->
# ListViewer

Ritynojams saroksts ar kursoru, sovā rūmeitī: Turbo Vision `TListViewer`. Jis zeimej sovys rindys pats, tuodēļ rinda ir kaida nabejs vierteiba, nikod lūgreiks; ritjūsla paruodās lobajā rūmeitī, kolīdz saroksts ir garuoks par sovom rindom. [TreeView](tree-view.md), [FileList](file-list.md) i [HistoryList](history-list.md) ir taidi saroksti.

![Kruosu shemu saroksts dialogā, kursors iz „nord”](../../en/widgets/shots/list-viewer.svg)

## Īzeimēšonā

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

Dialogā saroksts ir bez sova rūmeiša (`framed: False`), kai DOS Navigator: dialoga rūmeits ir gona, i ritjūsla aizjem pādejū kolonu. `items` i `cursor` dabuon suoku vierteibu, nikod pīsaisti: saroksts pats puorvītoj kursoru, i sarokstu aizstuoj, a na maina vītā, kab tys skaiteitūs maineits (`schemes.items = [*schemes.items, "ember"]`).

## Python kodā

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

`selected` ir elements zam kursora (`schemes.selected == "nord"`), voi `None` tukšā sarokstā.

Kū rinda soka, rūmeiša paraksti i kū nūzeimoj Enter, ir metodys, kuras puorraksteit:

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

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `items` | `[]` | Kas tiek saroksteits. Dabuon suoku vierteibu, nikod pīsaisti; kab maineitu, aizstuojit jū. |
| `cursor` | `0` | Rinda, iz kuras ir kursors. Dabuon suoku vierteibu, nikod pīsaisti. |
| `scroll` | `0` | Pyrmuo radzamuo rinda; jei sekoj kursoram poša. |
| `header` | `0` | Rindys, kas tiek paturātys zam viersejuo rūmeiša kolonu viersrokstim. |
| `framed` | `True` | Voi saroksts zeimej sovu rūmeiti; izslāgtam ritjūsla aizjem pādejū kolonu. |
| `tooltips` | `[]` | Padūms kotram elementam, elementu seceibā. |
| `page_keys` | `True` | Voi PgUp i PgDn ritynoj sarokstu pa lopom; izslāgtam jī īt tuoļuok iz uoru (šķierkļu skotam). |
| `error` | `None` | Viests, kas tiek ruodeits rindu vītā. |

Kursora rinda ir radzama tikai, cikom sarokstam ir tastatura.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Up, Down | Īprīkšejuo voi nuokamuo rinda |
| PgUp, PgDn | Lopa iz augšu voi iz zamu |
| Home, End | Pyrmuo voi pādejuo rinda |
| Enter | `choose()`: nikuo, cikom apakšklase nasoka cytaiž |

Klikšķs puorvītoj kursoru, i paturāta poga jū vylk, ritynojūt aiz molom; dubultklikšķs ir `choose()`; pelis ritenis ritynoj par trejom rindom.

## Verīs ari

- [`ListViewer` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
