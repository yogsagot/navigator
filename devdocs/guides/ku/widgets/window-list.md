<!-- source: 4d80a046ef86 -->
# WindowList

Lîsteyek ku rêzên wê pace ne: `TWindowList`-a DOS Navigator-ê, lîsteya di nav
[Rêveberê paceyan](window-manager-dialog.md) de. Her rêz hejmara paceyê û `list_name()`-a wê ye; nîşanker li ser wê
paceyê ye ku kar li ser bê kirin, ji ber vê yekê tu lîsteyeke paralel nayê hevgav girtin.

![Lîsteyek ji sê paceyan di diyalogekê de, her yek bi hejmara xwe](../../en/widgets/shots/window-list.svg)

## Di nîşankirinê de

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

Lîste ji Python-ê tê tije kirin: `dialog.windows.show(desktop.windows())`.

## Di Python-ê de

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` wan rêz dike, ji her paceyeke nû carekê `list_name()`-a wê dipirse; paceya ku navê wê vala ye tê
derxistin. `selected` paceya di bin nîşankerê de ye.

## Taybetmendî

`WindowList` [ListViewer](list-viewer.md)-ek e; `items`-a wê pace ne.

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `items` | `[]` | Paceyên rêzkirî; bi `show()` tên danîn. |
| `cursor` | `0` | Rêza ku nîşanker li ser e. |
| `selected` | | Paceya di bin nîşankerê de, an None. |

## Bûyer û bişkojk

| Bişkojk | Çi dike |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Nîşankerê diguhêze |
| Enter, du tikandin | `ChosenEvent` dişîne, `node`-a wê pace ye |
| 1 .. 9 | Paceya bi wê hejmarê rasterast hildibijêre |

## Binêre jî

- [`WindowList` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Pace û menu](../10-windows-and-menus.md)
