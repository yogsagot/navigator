<!-- source: 5b7e60cc24ee -->
# ListViewer

Görgethető lista kurzorral, saját kereten belül: a Turbo Vision `TListViewer`-e. A sorait maga rajzolja, így egy
sor bármilyen érték lehet, de sosem widget; amint a lista hosszabb, mint ahány sora van, a jobb oldali kereten
görgetősáv jelenik meg. A [TreeView](tree-view.md), a [FileList](file-list.md) és a [HistoryList](history-list.md)
ilyen fajta listák.

![Színsémák listája egy párbeszédablakban, a kurzor a „nord” elemen](../../en/widgets/shots/list-viewer.svg)

## A jelölőnyelvben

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

Egy párbeszédablakban a lista saját keret nélkül áll (`framed: False`), ahogyan a DOS Navigatorban: a
párbeszédablak kerete elég, a görgetősáv pedig az utolsó oszlopot foglalja el. Az `items` és a `cursor` kezdőértéket
kap, sosem kötést: a kurzort a lista maga mozgatja, és egy listát le kell cserélni, nem helyben módosítani, hogy
változásnak számítson (`schemes.items = [*schemes.items, "ember"]`).

## Pythonban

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

A `selected` a kurzor alatti elem (`schemes.selected == "nord"`), üres listában pedig `None`.

Hogy egy sor mit mutat, mik a keret feliratai, és mit jelent az Enter, azok felülírható metódusok:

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

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `items` | `[]` | Ami listázva van. Kezdőértéket kap, sosem kötést; a módosításhoz cserélje le. |
| `cursor` | `0` | A sor, amelyen a kurzor áll. Kezdőértéket kap, sosem kötést. |
| `scroll` | `0` | Az első látható sor; magától követi a kurzort. |
| `header` | `0` | A felső keret alatt megtartott sorok, oszlopfejlécekhez. |
| `framed` | `True` | Rajzol-e a lista saját keretet; kikapcsolva a görgetősáv az utolsó oszlopot foglalja el. |
| `tooltips` | `[]` | Elemenként egy tipp, az elemek sorrendjében. |
| `page_keys` | `True` | Lapozza-e a PgUp és a PgDn a listát; kikapcsolva kifelé továbbhaladnak (egy lapnézetnek). |
| `error` | `None` | Egy üzenet, amely a sorok helyén jelenik meg. |

A kurzorsor csak addig látszik, amíg a lista birtokolja a billentyűzetet.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Up, Down | Az előző vagy a következő sor |
| PgUp, PgDn | Egy oldallal feljebb vagy lejjebb |
| Home, End | Az első vagy az utolsó sor |
| Enter | `choose()`: semmi, amíg egy alosztály mást nem mond |

Egy kattintás mozgatja a kurzort, a lenyomva tartott gomb pedig húzza, a széleken túl görgetve; a dupla kattintás
`choose()`; a görgő három sort görget.

## Lásd még

- [`ListViewer` a könyvtári referenciában](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
