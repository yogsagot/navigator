<!-- source: c47ab470ac06 -->
# DockLayout

Vaikai, prigludę prie kraštų, o tai, kas lieka viduryje, užpildoma. Kiekvienas vaikas nurodo, kur, savo `dock`
stiliaus užuomina, ir kokio storio, savo `basis`. Pats jis nieko nepiešia; čia jis dialogo lange laiko du sąrašus ir
dvi teksto eilutes.

![Dialogo langas su eilute, prigludusia viršuje, eilute apačioje, sąrašu kairėje ir sąrašu, užpildančiu likusią vietą](../../en/widgets/shots/dock-layout.svg)

## Žymėjime

Užuominos rašomos vaiko `style:` bloke. Kraštų vaikai atsiriekia savo juostas iš to, kas liko, ta tvarka, kuria eina,
todėl pirmasis `top` yra viršutinis, o po jo einantis `left` prasideda po juo.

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

## Python kalba

Tos pačios užuominos nurodomos su `merge_style`, atvaizdžiu arba deklaracijų eilute:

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

## Užuominos, nuskaitomos iš kiekvieno vaiko

| Užuomina | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` arba `none`. |
| `basis` | `0` | Vaiko storis prie jo krašto: eilutės `top` ir `bottom` atveju, stulpeliai `left` ir `right` atveju. |

- Kiekvienas `fill` vaikas gauna **tą patį** likusį stačiakampį, todėl keli tokie yra sluoksniai, vėlesnis piešiamas
  ant ankstesnio; jie išdėstomi po visų kraštų, kad ir kur būtų tarp vaikų.
- `none` palieka vaiko geometriją nepakeistą: tam, kas plūduriuoja virš kitų.
- Paslėptas vaikas negauna juostos, o kiti užima jo vietą.

Išdėstymas neturi savų savybių.

## Taip pat žr.

- [`DockLayout` bibliotekos žinyne](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md#išdėstymai)
