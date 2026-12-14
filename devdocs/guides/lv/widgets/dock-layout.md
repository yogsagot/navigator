<!-- source: c47ab470ac06 -->
# DockLayout

Bērni, piestiprināti pie malām, un tas, kas paliek vidū, aizpildīts. Katrs bērns ar savu stila norādi `dock` pasaka,
kur, un ar savu `basis`, cik biezs. Pats tas neko nezīmē; šeit tas dialogā tur divus sarakstus un divas teksta rindas.

![Dialogs ar rindu, piestiprinātu augšā, rindu apakšā, sarakstu kreisajā pusē un sarakstu, kas aizpilda atlikušo](../../en/widgets/shots/dock-layout.svg)

## Iezīmēšanā

Norādes raksta bērna blokā `style:`. Malu bērni nogriež savas joslas no atlikušā tādā secībā, kādā tie nāk, tāpēc
pirmais `top` ir visaugstākais, un `left` aiz tā sākas zem tā.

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

## Python kodā

Tās pašas norādes dod ar `merge_style` kā vārdnīcu vai deklarāciju virkni:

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

## Norādes, nolasītas no katra bērna

| Norāde | Noklusējums | Kas tā ir |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` vai `none`. |
| `basis` | `0` | Bērna biezums pret tā malu: rindas `top` un `bottom` gadījumā, kolonnas `left` un `right` gadījumā. |

- Katrs `fill` bērns saņem **to pašu** atlikušo taisnstūri, tāpēc vairāki no tiem ir slāņi, vēlākais uzzīmēts pāri
  agrākajam; tos izvieto pēc visām malām neatkarīgi no tā, kur tie ir starp bērniem.
- `none` atstāj bērna ģeometriju neskartu: kaut kam, kas peld pāri pārējam.
- Paslēpts bērns joslu nesaņem, un citi aizņem tā vietu.

Izkārtojumam nav savu īpašību.

## Skatīt arī

- [`DockLayout` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md#izkārtojumi)
