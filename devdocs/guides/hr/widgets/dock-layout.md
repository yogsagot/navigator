<!-- source: c47ab470ac06 -->
# DockLayout

Djeca pričvršćena uz rubove, a ono što ostane u sredini ispunjeno. Svako dijete stilskim naputkom `dock` kaže gdje, a svojim `basis` koliko je debelo. Samo ništa ne iscrtava; ovdje u dijaloškom okviru drži dva popisa i dva retka teksta.

![Dijaloški okvir s retkom pričvršćenim na vrhu, jednim na dnu, popisom slijeva i popisom koji ispunjava ostatak](../../en/widgets/shots/dock-layout.svg)

## U označavanju

Naputci idu u djetetov blok `style:`. Djeca uz rubove odsijecaju svoje trake od preostalog prostora redom kojim dolaze, pa je prvi `top` najviši, a `left` nakon njega počinje ispod njega.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## U Pythonu

Isti se naputci zadaju metodom `merge_style`, kao mapiranje ili kao niz deklaracija:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Naputci, očitani sa svakog djeteta

| Naputak | Zadano | Što je |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` ili `none`. |
| `basis` | `0` | Debljina djeteta uz njegov rub: retci za `top` i `bottom`, stupci za `left` i `right`. |

- Svako dijete `fill` dobiva **isti** preostali pravokutnik, pa je nekoliko njih slojeva, kasnije iscrtano preko ranijega; smještaju se nakon svih rubova, gdje god se našli među djecom.
- `none` ne dira geometriju djeteta: za nešto što lebdi iznad ostalog.
- Skriveno dijete ne dobiva traku, a ostala zauzimaju njegov prostor.

Raspored nema vlastitih svojstava.

## Vidi također

- [`DockLayout` u referentnom priručniku knjižnice](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md#rasporedi)
