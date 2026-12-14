<!-- source: c47ab470ac06 -->
# DockLayout

Lapsed kinnitatud servade külge ja kõik, mis keskele jääb, täidetud. Iga laps ütleb oma stiilivihjega `dock`, kuhu,
ja oma `basis`-ega, kui paksult. Ise ei joonista see midagi; siin hoiab see dialoogiaknas kaht loendit ja kaht
tekstirida.

![Dialoogiaken, kus üks rida on kinnitatud üles, üks alla, loend vasakule ja loend täidab ülejäänu](../../en/widgets/shots/dock-layout.svg)

## Märgistuses

Vihjed käivad lapse `style:`-plokki. Servalapsed lõikavad oma ribad ülejäänust nende tulemise järjekorras, nii et
esimene `top` on kõige ülemine ja sellele järgnev `left` algab selle alt.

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

## Pythonis

Samad vihjed antakse meetodiga `merge_style`, vastendusena või deklaratsioonistringina:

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

## Vihjed, loetud igalt lapselt

| Vihje | Vaikimisi | Mis see on |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` või `none`. |
| `basis` | `0` | Lapse paksus oma serva suhtes: read `top` ja `bottom` puhul, veerud `left` ja `right` puhul. |

- Iga `fill`-laps saab **sama** ülejäänud ristküliku, nii et mitu neist on kihid, hilisem joonistatud varasema
  peale; need paigutatakse pärast kõiki servi, olenemata sellest, kus nad laste seas tulevad.
- `none` jätab lapse geomeetria rahule: millegi jaoks, mis hõljub ülejäänu kohal.
- Peidetud laps ei saa riba ja teised võtavad selle ruumi.

Paigutusel pole oma omadusi.

## Vaata ka

- [`DockLayout` teegi teatmikus](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md#paigutused)
