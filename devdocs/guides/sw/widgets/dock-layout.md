<!-- source: c47ab470ac06 -->
# DockLayout

Watoto walioegeshwa dhidi ya kingo, na chochote kilichobaki katikati kikijazwa. Kila mtoto husema wapi kwa kidokezo chake cha mtindo `dock` na unene kiasi gani kwa `basis` yake. Hauchori chochote wenyewe; hapa unashikilia orodha mbili na mistari miwili ya maandishi katika kisanduku cha mazungumzo.

![Kisanduku cha mazungumzo chenye mstari ulioegeshwa juu, mmoja chini, orodha upande wa kushoto na orodha inayojaza kilichobaki](../../en/widgets/shots/dock-layout.svg)

## Katika markup

Vidokezo huenda katika kizuizi cha `style:` cha mtoto. Watoto wa kingo hukata vipande vyao kutoka kwa kilichobaki kwa mpangilio wanaokuja nao, kwa hiyo `top` ya kwanza ndiyo iliyo juu kabisa na `left` inayokuja baada yake huanzia chini yake.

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

## Katika Python

Vidokezo vilevile hutolewa kwa `merge_style`, kama ramani (mapping) au kama mfuatano wa matamko:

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

## Vidokezo vya muundo, vinavyosomwa kutoka kwa kila mtoto

| Kidokezo cha muundo | Chaguomsingi | Ni nini |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` au `none`. |
| `basis` | `0` | Unene wa mtoto dhidi ya ukingo wake: safu kwa `top` na `bottom`, safuwima kwa `left` na `right`. |

- Kila mtoto wa `fill` hupata mstatili **uleule** uliobaki, kwa hiyo kadhaa yao ni matabaka, la baadaye likichorwa juu ya la awali; huwekwa baada ya kila ukingo, popote wanapokuja kati ya watoto.
- `none` huiacha jiometri ya mtoto kama ilivyo: kwa kitu kinachoelea juu ya vingine.
- Mtoto aliyefichwa hapati kipande, na wengine huchukua nafasi yake.

Muundo hauna sifa zake wenyewe.

## Tazama pia

- [`DockLayout` katika marejeo ya maktaba](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md#miundo)
