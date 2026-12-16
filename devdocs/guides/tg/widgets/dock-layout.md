<!-- source: c47ab470ac06 -->
# DockLayout

Фарзандоне, ки ба канорҳо часпонида шудаанд, ва он чи дар мобайн боқӣ мемонад, пур карда мешавад. Ҳар фарзанд бо
ишораи услуби `dock`-и худ мегӯяд, ки дар куҷо, ва бо `basis`-и худ, ки чӣ қадар ғафс. Худи он ҳеҷ чиз намекашад; дар
ин ҷо он ду рӯйхат ва ду сатри матнро дар равзанаи гуфтугӯ нигоҳ медорад.

![Равзанаи гуфтугӯ бо сатре, ки ба боло часпонида шудааст, сатре дар поён, рӯйхате дар чап ва рӯйхате, ки боқимондаро пур мекунад](../../en/widgets/shots/dock-layout.svg)

## Дар нишонагузорӣ

Ишораҳо дар блоки `style:`-и фарзанд меоянд. Фарзандони канорӣ навори худро аз он чи боқӣ мондааст, бо тартиби
омаданашон мебуранд, бинобар ин `top`-и аввал аз ҳама болотар аст ва `left`-е, ки баъд аз он меояд, дар зери он оғоз
мешавад.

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

## Дар Python

Ҳамон ишораҳо бо `merge_style` дода мешаванд, ҳамчун луғат (mapping) ё сатри эълонҳо:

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

## Ишораҳо, ки аз ҳар фарзанд хонда мешаванд

| Ишора | Пешфарз | Чист |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` ё `none`. |
| `basis` | `0` | Ғафсии фарзанд дар назди канори худ: сатрҳо барои `top` ва `bottom`, сутунҳо барои `left` ва `right`. |

- Ҳар фарзанди `fill` **ҳамон як** росткунҷаи боқимондаро мегирад, бинобар ин якчандтои онҳо қабатҳо мебошанд: онҳое, ки
  дертар меоянд, болои пештараҳо кашида мешаванд; онҳо пас аз ҳамаи канорҳо ҷойгир карда мешаванд, новобаста аз он ки дар
  байни фарзандон дар куҷо меоянд.
- `none` геометрияи фарзандро бетағйир мегузорад: барои чизе, ки болои боқимонда шино мекунад.
- Фарзанди пинҳон навор намегирад ва дигарон ҷои онро мегиранд.

Ҷойгиркунӣ хосиятҳои худ надорад.

## Инчунин нигаред

- [`DockLayout` дар маълумотномаи китобхона](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md#ҷойгиркуниҳо)
