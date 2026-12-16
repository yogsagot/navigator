<!-- source: 5b7e60cc24ee -->
# ListViewer

Skrunanlegur listi með bendli, innan í eigin ramma: `TListViewer` Turbo Vision. Hann teiknar línurnar sínar sjálfur,
svo lína er hvaða gildi sem er, aldrei viðmótshluti; skrunstika birtist á hægri rammanum þegar listinn er lengri en
línurnar hans. [TreeView](tree-view.md), [FileList](file-list.md) og [HistoryList](history-list.md) eru listar af
þessu tagi.

![Listi yfir litasamsetningar í svarglugga, bendillinn á „nord“](../../en/widgets/shots/list-viewer.svg)

## Í ívafi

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

Í svarglugga er listi án eigin ramma (`framed: False`), eins og hjá DOS Navigator: rammi svargluggans nægir og
skrunstikan tekur síðasta dálkinn. `items` og `cursor` fá upphafsgildi, eru aldrei bundin: listinn færir bendilinn
sjálfur, og lista er skipt út, ekki breytt á staðnum, til að hann teljist breyttur
(`schemes.items = [*schemes.items, "ember"]`).

## Í Python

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

`selected` er atriðið undir bendlinum (`schemes.selected == "nord"`), eða `None` í tómum lista.

Hvað lína segir, yfirskriftir rammans og hvað Enter þýðir eru aðferðir sem hægt er að yfirskrifa:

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

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `items` | `[]` | Það sem er sýnt. Fær upphafsgildi, aldrei bundið; skiptu því út til að breyta því. |
| `cursor` | `0` | Línan sem bendillinn er á. Fær upphafsgildi, aldrei bundið. |
| `scroll` | `0` | Fyrsta línan sem sést; hún fylgir bendlinum sjálfkrafa. |
| `header` | `0` | Línur sem haldið er undir efri rammanum, fyrir dálkafyrirsagnir. |
| `framed` | `True` | Hvort listinn teiknar eigin ramma; ef ekki tekur skrunstikan síðasta dálkinn. |
| `tooltips` | `[]` | Ein ábending á hvert atriði, í röð atriðanna. |
| `page_keys` | `True` | Hvort PgUp og PgDn fletta listanum um síðu; ef ekki fara þeir áfram út á við (til flipasýnar). |
| `error` | `None` | Skilaboð sem sýnd eru í stað línanna. |

Bendillínan sést aðeins meðan listinn hefur lyklaborðið.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Up, Down | Fyrri eða næsta lína |
| PgUp, PgDn | Síðu upp eða niður |
| Home, End | Fyrsta eða síðasta lína |
| Enter | `choose()`: ekkert, þar til undirklasi segir annað |

Smellur færir bendilinn og haldinn hnappur dregur hann og skrunar út fyrir jaðrana; tvísmellur er `choose()`;
skrunhjólið skrunar um þrjár línur.

## Sjá einnig

- [`ListViewer` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
