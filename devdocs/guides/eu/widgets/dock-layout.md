<!-- source: c47ab470ac06 -->
# DockLayout

Haurrak ertzen kontra atrakatuta, eta erdian geratzen dena beteta. Haur bakoitzak bere `dock` estilo-aholkuarekin
adierazten du non, eta bere `basis` propietatearekin zein lodi. Berak ez du ezer margotzen; hemen bi zerrenda eta bi
testu-lerro ditu elkarrizketa-koadro batean.

![Elkarrizketa-koadro bat: lerro bat goian atrakatuta, beste bat behean, zerrenda bat ezkerrean eta beste zerrenda bat gainerakoa betetzen](../../en/widgets/shots/dock-layout.svg)

## Markaketan

Aholkuak haurraren `style:` blokean doaz. Ertzeko haurrek beren zerrendak geratzen denetik ebakitzen dituzte, agertzen
diren ordenan; beraz, lehen `top` haurra goiena da, eta haren ondorengo `left` bat haren azpian hasten da.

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

## Pythonen

Aholku berak `merge_style` metodoarekin ematen dira, mapa batekin edo erazagupen-kate batekin:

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

## Aholkuak, haur bakoitzetik irakurriak

| Aholkua | Lehenetsia | Zer den |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` edo `none`. |
| `basis` | `0` | Haurraren lodiera bere ertzaren kontra: errenkadak `top` eta `bottom` kasuetan, zutabeak `left` eta `right` kasuetan. |

- `fill` haur guztiek soberan geratzen den laukizuzen **bera** jasotzen dute; beraz, horietako hainbat geruzak dira,
  geroagokoa lehenagokoaren gainean margotuta; ertz guztien ondoren kokatzen dira, haurren artean non agertzen diren
  gorabehera.
- `none` balioak haurraren geometria bere horretan uzten du: gainerakoaren gainean flotatzen duen zerbaitentzat.
- Ezkutuko haur batek ez du zerrendarik jasotzen, eta besteek haren lekua hartzen dute.

Antolamenduak ez du bere propietaterik.

## Ikusi hauek ere

- [`DockLayout` liburutegiaren erreferentzian](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md#antolamenduak)
