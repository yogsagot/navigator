<!-- source: c47ab470ac06 -->
# DockLayout

Börn fest við jaðrana og það sem eftir er í miðjunni fyllt. Hvert barn segir hvar með stílvísbendingunni `dock` og hve þykkt með `basis`. Hún teiknar ekkert sjálf; hér geymir hún tvo lista og tvær textalínur í svarglugga.

![Svargluggi með línu fasta efst, aðra neðst, lista til vinstri og lista sem fyllir afganginn](../../en/widgets/shots/dock-layout.svg)

## Í ívafi

Vísbendingarnar fara í `style:`-blokk barnsins. Börnin við jaðrana skera ræmur sínar af því sem eftir er í þeirri röð sem þau koma, svo að fyrsta `top` er efst og `left` sem kemur á eftir því byrjar fyrir neðan það.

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

## Í Python

Sömu vísbendingar eru gefnar með `merge_style`, sem vörpun eða yfirlýsingastrengur:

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

## Vísbendingar, lesnar af hverju barni

| Vísbending | Sjálfgefið | Hvað hún er |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` eða `none`. |
| `basis` | `0` | Þykkt barnsins upp við jaðarinn sinn: línur fyrir `top` og `bottom`, dálkar fyrir `left` og `right`. |

- Hvert `fill`-barn fær **sama** afgangsrétthyrninginn, svo að séu þau fleiri en eitt eru þau lög, þar sem það síðara er teiknað yfir það fyrra; þeim er komið fyrir á eftir öllum jöðrum, hvar sem þau standa meðal barnanna.
- `none` lætur rúmfræði barnsins í friði: fyrir eitthvað sem svífur yfir hinu.
- Falið barn fær enga ræmu og hin taka pláss þess.

Uppröðunin hefur enga eigin eiginleika.

## Sjá einnig

- [`DockLayout` í uppflettiriti forritasafns](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md#uppraðanir)
