<!-- source: c47ab470ac06 -->
# DockLayout

Zarok li keviyan têne girêdan (dock), û çi ku di navê de dimîne tê tije kirin. Her zarok bi şîreta şêwazê ya xwe `dock` dibêje li ku, û bi `basis`-a xwe dibêje çiqas stûr. Ew bi xwe tiştekî xêz nake; li vir du lîste û du rêzên nivîsê di diyalogekê de digire.

![Diyalogek bi rêzekê li jor girêdayî, yekê li jêr, lîsteyekê li çepê û lîsteyekê ku yê mayî tije dike](../../en/widgets/shots/dock-layout.svg)

## Di nîşankirinê de

Şîret dikevin bloka `style:` a zarokê. Zarokên keviyan bi rêza ku tên, şeritên xwe ji tiştê mayî jê dikin, ji ber vê yekê `top`-a yekem ya herî jorîn e û `left`-ek piştî wê li binê wê dest pê dike.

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

## Di Python-ê de

Heman şîret bi `merge_style` têne dayîn, bi mapping-ekê an rêzeke danasînê:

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

## Şîret, ji her zarokê têne xwendin

| Şîret | Pêşdanasîn | Çi ye |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` an `none`. |
| `basis` | `0` | Stûrahiya zarokê li hember keviya wê: rêz ji bo `top` û `bottom`, stûn ji bo `left` û `right`. |

- Her zarokeke `fill` **heman** çargoşeya mayî distîne, ji ber vê yekê çend ji wan qat in, ya paşîn li ser ya berê tê xêz kirin; ew piştî hemû keviyan têne bi cih kirin, li ku derê di nav zarokan de bên jî.
- `none` geometriya zarokê wek xwe dihêle: ji bo tiştekî ku li ser yên mayî diherike.
- Zarokeke veşartî şeritekê nastîne, û yên din cihê wê digirin.

Rêzkirin taybetmendiyên xwe tune.

## Binêre jî

- [`DockLayout` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md#rêzkirin)
