<!-- source: 5b7e60cc24ee -->
# ListViewer

Kurtsoredun zerrenda korrigarri bat, bere marko propioaren barruan: Turbo Vision-en `TListViewer`. Bere errenkadak
berak margotzen ditu; beraz, errenkada bat edozein balio da, inoiz ez widget bat; korritze-barra bat agertzen da
eskuineko markoan zerrenda bere errenkadak baino luzeagoa denean. [TreeView](tree-view.md), [FileList](file-list.md)
eta [HistoryList](history-list.md) mota honetako zerrendak dira.

![Kolore-eskemen zerrenda bat elkarrizketa-koadro batean, kurtsorea "nord" elementuan duela](../../en/widgets/shots/list-viewer.svg)

## Markaketan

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

Elkarrizketa-koadro batean zerrendak ez du bere markorik (`framed: False`), DOS Navigator-en bezala:
elkarrizketa-koadroaren markoa nahikoa da, eta korritze-barrak azken zutabea hartzen du. `items` eta `cursor`
hasieratu egiten dira, inoiz ez lotu: zerrendak berak mugitzen du kurtsorea, eta zerrenda bat ordeztu egin behar da,
ez bertan aldatu, aldatutzat har dadin (`schemes.items = [*schemes.items, "ember"]`).

## Pythonen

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

`selected` kurtsorearen azpiko elementua da (`schemes.selected == "nord"`), edo `None` zerrenda huts batean.

Errenkada batek zer dioen, markoaren etiketak eta Enter teklak zer esan nahi duen gainidazteko metodoak dira:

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

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `items` | `[]` | Zerrendatzen dena. Hasieratu egiten da, inoiz ez lotu; ordeztu ezazu aldatzeko. |
| `cursor` | `0` | Kurtsorea dagoen errenkada. Hasieratu egiten da, inoiz ez lotu. |
| `scroll` | `0` | Erakusten den lehen errenkada; kurtsoreari berez jarraitzen dio. |
| `header` | `0` | Goiko markoaren azpian gordetzen diren lerroak, zutabe-izenburuetarako. |
| `framed` | `True` | Zerrendak bere markoa marrazten duen; desaktibatuta, korritze-barrak azken zutabea hartzen du. |
| `tooltips` | `[]` | Aholku bat elementu bakoitzeko, elementuen ordenan. |
| `page_keys` | `True` | PgUp eta PgDn teklek zerrenda orrika mugitzen duten; desaktibatuta, kanporantz pasatzen dira (fitxa-ikuspegi batera). |
| `error` | `None` | Errenkaden ordez erakusten den mezu bat. |

Kurtsorearen errenkada zerrendak teklatua duen bitartean baino ez da ageri.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Up, Down | Aurreko edo hurrengo errenkada |
| PgUp, PgDn | Orri bat gora edo behera |
| Home, End | Lehen edo azken errenkada |
| Enter | `choose()`: ezer ez, azpiklase batek besterik esan arte |

Klik batek kurtsorea mugitzen du eta botoia sakatuta edukitzeak arrastatu egiten du, ertzetatik harago korrituz; klik
bikoitza `choose()` da; sagu-gurpilak hiru errenkada korritzen ditu.

## Ikusi hauek ere

- [`ListViewer` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
