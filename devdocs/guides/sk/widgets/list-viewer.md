<!-- source: 5b7e60cc24ee -->
# ListViewer

Rolovateľný zoznam s kurzorom vo vlastnom rámčeku: `TListViewer` z Turbo Vision. Svoje riadky vykresľuje sám, takže
riadok je ľubovoľná hodnota, nikdy nie widget; posuvník sa objaví na pravom okraji rámčeka, keď je zoznam dlhší ako
jeho riadky. [TreeView](tree-view.md), [FileList](file-list.md) a [HistoryList](history-list.md) sú zoznamy tohto
druhu.

![Zoznam farebných schém v dialógovom okne, kurzor na „nord“](../../en/widgets/shots/list-viewer.svg)

## V značkovaní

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

V dialógovom okne je zoznam bez vlastného rámčeka (`framed: False`), ako to bolo v DOS Navigatore: rámček
dialógového okna stačí a posuvník zaberie posledný stĺpec. `items` a `cursor` sa nastavujú počiatočnou hodnotou,
nikdy sa neviažu: zoznam posúva kurzor sám a zoznam sa musí nahradiť, nie zmeniť na mieste, aby sa zmena prejavila
(`schemes.items = [*schemes.items, "ember"]`).

## V Pythone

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

`selected` je položka pod kurzorom (`schemes.selected == "nord"`), alebo `None` v prázdnom zozname.

Čo hovorí riadok, popisy v rámčeku a čo znamená Enter, sú metódy na prepísanie:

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

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `items` | `[]` | Čo sa zobrazuje. Nastavuje sa počiatočnou hodnotou, nikdy sa neviaže; pri zmene ho nahraďte. |
| `cursor` | `0` | Riadok, na ktorom je kurzor. Nastavuje sa počiatočnou hodnotou, nikdy sa neviaže. |
| `scroll` | `0` | Prvý zobrazený riadok; sám nasleduje kurzor. |
| `header` | `0` | Riadky ponechané pod horným okrajom rámčeka, pre nadpisy stĺpcov. |
| `framed` | `True` | Či zoznam kreslí vlastný rámček; bez neho zaberie posuvník posledný stĺpec. |
| `tooltips` | `[]` | Bublinová nápoveda pre každú položku, v poradí položiek. |
| `page_keys` | `True` | Či PgUp a PgDn listujú zoznamom po stranách; ak nie, odovzdajú sa ďalej von (zobrazeniu s kartami). |
| `error` | `None` | Správa zobrazená namiesto riadkov. |

Riadok s kurzorom je vidieť len vtedy, keď má zoznam klávesnicu.

## Klávesy

| Kláves | Čo robí |
|---|---|
| Up, Down | Predchádzajúci alebo ďalší riadok |
| PgUp, PgDn | O stranu vyššie alebo nižšie |
| Home, End | Prvý alebo posledný riadok |
| Enter | `choose()`: nič, kým to podtrieda neurčí |

Kliknutie presunie kurzor a podržané tlačidlo ho ťahá, pričom za okrajmi zoznam roluje; dvojklik je `choose()`;
koliesko roluje o tri riadky.

## Pozri tiež

- [`ListViewer` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
