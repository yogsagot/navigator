<!-- source: 5b7e60cc24ee -->
# ListViewer

Kursoriga keritav loend omaenda raamis: Turbo Visioni `TListViewer`. See joonistab oma read ise, nii et rida on mis
tahes väärtus, mitte kunagi vidin; kerimisriba ilmub paremale raamile, kui loend on pikem kui selle read.
[TreeView](tree-view.md), [FileList](file-list.md) ja [HistoryList](history-list.md) on seda liiki loendid.

![Värviskeemide loend dialoogiaknas, kursor real „nord“](../../en/widgets/shots/list-viewer.svg)

## Märgistuses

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

Dialoogiaknas jääb loend ilma oma raamita (`framed: False`), nagu DOS Navigatoris: dialoogi raamist piisab ja
kerimisriba võtab viimase veeru. `items` ja `cursor` antakse algväärtusega, neid ei seota kunagi: loend liigutab
kursorit ise ning loend tuleb muutunuks lugemiseks asendada, mitte kohapeal muuta
(`schemes.items = [*schemes.items, "ember"]`).

## Pythonis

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

`selected` on kursori all olev element (`schemes.selected == "nord"`) või tühjas loendis `None`.

Mida rida ütleb, raami pealdised ja mida Enter tähendab, on ülekirjutatavad meetodid:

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

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `items` | `[]` | Mida loetletakse. Antakse algväärtusega, ei seota kunagi; muutmiseks asendage see. |
| `cursor` | `0` | Rida, millel kursor on. Antakse algväärtusega, ei seota kunagi. |
| `scroll` | `0` | Esimene näidatav rida; see järgib kursorit ise. |
| `header` | `0` | Ülemise raami alla jäetud read veerupäiste jaoks. |
| `framed` | `True` | Kas loend joonistab oma raami; väljas olles võtab kerimisriba viimase veeru. |
| `tooltips` | `[]` | Vihje (tooltip) iga elemendi kohta, elementide järjekorras. |
| `page_keys` | `True` | Kas PgUp ja PgDn keeravad loendis lehte; väljas olles antakse need edasi väljapoole (kaartidega vaatele). |
| `error` | `None` | Teade, mida näidatakse ridade asemel. |

Kursori rida on näha ainult siis, kui klaviatuur on loendil.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Up, Down | Eelmine või järgmine rida |
| PgUp, PgDn | Lehekülg üles või alla |
| Home, End | Esimene või viimane rida |
| Enter | `choose()`: mitte midagi, kuni alamklass ütleb |

Klõps liigutab kursorit ja allhoitud nupp lohistab seda, kerides servadest edasi; topeltklõps on `choose()`;
hiireratas kerib kolm rida.

## Vaata ka

- [`ListViewer` teegi teatmikus](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
