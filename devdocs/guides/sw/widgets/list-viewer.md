<!-- source: 5b7e60cc24ee -->
# ListViewer

Orodha inayosogezwa yenye kishale, ndani ya fremu yake yenyewe: `TListViewer` ya Turbo Vision. Huchora safu zake yenyewe, kwa hiyo safu ni thamani yoyote, kamwe si wijeti; upau wa kusogeza huonekana kwenye fremu ya kulia mara orodha inapokuwa ndefu kuliko safu zake. [TreeView](tree-view.md), [FileList](file-list.md) na [HistoryList](history-list.md) ni orodha za aina hii.

![Orodha ya mipango ya rangi katika kisanduku cha mazungumzo, kishale kikiwa kwenye "nord"](../../en/widgets/shots/list-viewer.svg)

## Katika markup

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

Katika kisanduku cha mazungumzo orodha huwa bila fremu yake yenyewe (`framed: False`), kama ilivyokuwa katika DOS Navigator: fremu ya kisanduku inatosha, na upau wa kusogeza huchukua safu wima ya mwisho. `items` na `cursor` hupewa thamani ya kuanzia, kamwe hazifungwi: orodha husogeza kishale yenyewe, na orodha hubadilishwa kwa nyingine, si kubadilishwa mahali ilipo, ili ihesabiwe kuwa imebadilika (`schemes.items = [*schemes.items, "ember"]`).

## Katika Python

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

`selected` ni kipengee kilicho chini ya kishale (`schemes.selected == "nord"`), au `None` katika orodha tupu.

Kile safu inachosema, maelezo ya fremu na maana ya Enter ni mbinu (method) za kubatilisha:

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

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `items` | `[]` | Kinachoorodheshwa. Hupewa thamani ya kuanzia, kamwe hakifungwi; kibadilishe kwa kingine ili kukibadilisha. |
| `cursor` | `0` | Safu ambayo kishale kipo. Hupewa thamani ya kuanzia, kamwe hakifungwi. |
| `scroll` | `0` | Safu ya kwanza inayoonyeshwa; hufuata kishale yenyewe. |
| `header` | `0` | Mistari inayohifadhiwa chini ya fremu ya juu, kwa vichwa vya safu wima. |
| `framed` | `True` | Ikiwa orodha huchora fremu yake yenyewe; ikizimwa, upau wa kusogeza huchukua safu wima ya mwisho. |
| `tooltips` | `[]` | Kidokezo kwa kila kipengee, kwa mpangilio wa vipengee. |
| `page_keys` | `True` | Ikiwa PgUp na PgDn husogeza orodha ukurasa mzima; ikizimwa, hupita nje (kwa mwonekano wa vichupo). |
| `error` | `None` | Ujumbe unaoonyeshwa mahali pa safu. |

Safu ya kishale huonekana tu wakati orodha ina kibodi.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Up, Down | Safu iliyotangulia au inayofuata |
| PgUp, PgDn | Ukurasa mmoja juu au chini |
| Home, End | Safu ya kwanza au ya mwisho |
| Enter | `choose()`: hakuna kitu, hadi darasa dogo liseme |

Kubofya husogeza kishale na kitufe kilichoshikiliwa hukiburuta, kikisogeza zaidi ya kingo; kubofya mara mbili ni `choose()`; gurudumu husogeza safu tatu.

## Tazama pia

- [`ListViewer` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
