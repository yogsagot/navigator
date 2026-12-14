<!-- source: c47ab470ac06 -->
# DockLayout

Mga child na naka-dock sa mga gilid, at pinupuno ang anumang natitira sa gitna. Sinasabi ng bawat child kung saan sa
pamamagitan ng style hint nitong `dock` at kung gaano kakapal sa pamamagitan ng `basis` nito. Wala itong iginuguhit
mismo; dito, may hawak itong dalawang listahan at dalawang linya ng teksto sa isang dialog box.

![Dialog box na may linyang naka-dock sa itaas, isa sa ibaba, listahan sa kaliwa at listahang pumupuno sa natitira](../../en/widgets/shots/dock-layout.svg)

## Sa markup

Nasa block na `style:` ng child ang mga hint. Hinihiwa ng mga child sa gilid ang kanilang mga piraso mula sa natitira
ayon sa pagkakasunod nila, kaya ang unang `top` ang pinakaitaas at nagsisimula sa ilalim nito ang `left` na kasunod
nito.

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

## Sa Python

Ibinibigay ang parehong mga hint sa pamamagitan ng `merge_style`, isang mapping o isang string ng mga declaration:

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

## Mga hint, binabasa mula sa bawat child

| Hint | Default | Ano ito |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` o `none`. |
| `basis` | `0` | Ang kapal ng child laban sa gilid nito: mga hilera para sa `top` at `bottom`, mga column para sa `left` at `right`. |

- Nakukuha ng bawat child na `fill` ang **iisang** natitirang parihaba, kaya mga layer ang ilan sa kanila, iginuguhit
  ang huli sa ibabaw ng nauna; inilalagay sila pagkatapos ng bawat gilid, saanman sila pumuwesto sa mga child.
- Hinahayaan ng `none` ang geometry ng child: para sa isang bagay na lumulutang sa ibabaw ng iba.
- Walang nakukuhang piraso ang nakatagong child, at kinukuha ng iba ang puwesto nito.

Walang sariling property ang layout.

## Tingnan din

- [`DockLayout` sa sanggunian ng library](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Mga dialog at control](../09-dialogs-and-controls.md#mga-layout)
