<!-- source: c47ab470ac06 -->
# DockLayout

Եզրերին կցված զավակներ, և մեջտեղում մնացածը լրացված։ Յուրաքանչյուր զավակ ասում է, թե որտեղ՝ իր `dock` ոճի հուշումով, և որքան հաստ՝ իր `basis`-ով։ Ինքն ինչ-որ բան չի նկարում. այստեղ այն երկխոսության պատուհանում պահում է երկու ցուցակ և տեքստի երկու տող։

![Երկխոսության պատուհան՝ վերևում կցված տողով, ներքևում մեկ այլ տողով, ձախում ցուցակով և մնացածը լրացնող ցուցակով](../../en/widgets/shots/dock-layout.svg)

## Նշագրման մեջ

Հուշումները գրվում են զավակի `style:` բլոկում։ Եզրերի զավակներն իրենց շերտերը կտրում են մնացած տարածքից այն հերթականությամբ, որով գալիս են, ուստի առաջին `top`-ը ամենավերևինն է, իսկ դրանից հետո եկող `left`-ը սկսվում է դրա տակից։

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

## Python-ում

Նույն հուշումները տրվում են `merge_style`-ով՝ արտապատկերման (mapping) կամ հայտարարությունների տողի տեսքով.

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

## Հուշումներ՝ կարդացված յուրաքանչյուր զավակից

| Հուշում | Լռելյայն | Ինչ է այն |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` կամ `none`։ |
| `basis` | `0` | Զավակի հաստությունը իր եզրի ուղղությամբ. տողեր՝ `top`-ի և `bottom`-ի համար, սյունակներ՝ `left`-ի և `right`-ի համար։ |

- `fill` հուշումով յուրաքանչյուր զավակ ստանում է **նույն** մնացորդային ուղղանկյունը, ուստի դրանցից մի քանիսը շերտեր են, և ավելի ուշ եկողը նկարվում է ավելի վաղ եկողի վրա. դրանք տեղադրվում են բոլոր եզրերից հետո, զավակների մեջ ինչ տեղում էլ որ գան։
- `none`-ը զավակի երկրաչափությանը ձեռք չի տալիս. սա մնացածի վրա լողացող ինչ-որ բանի համար է։
- Թաքցված զավակը շերտ չի ստանում, և նրա տեղը զբաղեցնում են մյուսները։

Դասավորությունը սեփական հատկություններ չունի։

## Տե՛ս նաև

- [`DockLayout` գրադարանի տեղեկատուում](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md#դասավորություններ)
