<!-- source: 5b7e60cc24ee -->
# ListViewer

Një listë që lëviz, me kursor, brenda një kornize të vetën: `TListViewer` i Turbo Vision. Ai i vizaton vetë rreshtat e
tij, prandaj një rresht është çfarëdo vlere, kurrë një widget; në kornizën e djathtë shfaqet një shirit lëvizjeje sapo
lista të jetë më e gjatë se rreshtat e tij. [TreeView](tree-view.md), [FileList](file-list.md) dhe
[HistoryList](history-list.md) janë lista të këtij lloji.

![Një listë skemash ngjyrash në një kuti dialogu, me kursorin te «nord»](../../en/widgets/shots/list-viewer.svg)

## Në shënjim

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

Në një kuti dialogu lista shkon pa kornizën e vet (`framed: False`), siç bënte ajo e DOS Navigator: korniza e kutisë së
dialogut mjafton, dhe shiriti i lëvizjes zë kolonën e fundit. `items` dhe `cursor` mbushen me një vlerë fillestare,
kurrë nuk lidhen: lista e lëviz vetë kursorin, dhe një listë zëvendësohet, jo ndryshohet në vend, që të llogaritet si e
ndryshuar (`schemes.items = [*schemes.items, "ember"]`).

## Në Python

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

`selected` është elementi nën kursor (`schemes.selected == "nord"`), ose `None` në një listë bosh.

Çfarë thotë një rresht, titujt e kornizës dhe çfarë do të thotë Enter janë metoda për t'u mbishkruar:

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

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `items` | `[]` | Çfarë listohet. Mbushet me një vlerë fillestare, kurrë nuk lidhet; zëvendësojeni për ta ndryshuar. |
| `cursor` | `0` | Rreshti ku ndodhet kursori. Mbushet me një vlerë fillestare, kurrë nuk lidhet. |
| `scroll` | `0` | Rreshti i parë i shfaqur; e ndjek kursorin vetë. |
| `header` | `0` | Rreshtat që mbahen nën kornizën e sipërme, për titujt e kolonave. |
| `framed` | `True` | Nëse lista vizaton kornizën e vet; kur është çaktivizuar, shiriti i lëvizjes zë kolonën e fundit. |
| `tooltips` | `[]` | Një këshillë për çdo element, sipas radhës së elementeve. |
| `page_keys` | `True` | Nëse PgUp dhe PgDn e lëvizin listën me faqe; kur është çaktivizuar, ato kalojnë jashtë (te një pamje me skeda). |
| `error` | `None` | Një mesazh që shfaqet në vend të rreshtave. |

Rreshti i kursorit shfaqet vetëm sa kohë që lista ka tastierën.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Up, Down | Rreshti i mëparshëm ose tjetër |
| PgUp, PgDn | Një faqe lart ose poshtë |
| Home, End | Rreshti i parë ose i fundit |
| Enter | `choose()`: asgjë, derisa ta thotë një nënklasë |

Një klikim e lëviz kursorin dhe një buton i mbajtur shtypur e tërheq, duke lëvizur listën përtej skajeve; një klikim i
dyfishtë është `choose()`; rrota e miut lëviz tre rreshta.

## Shihni edhe

- [`ListViewer` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
