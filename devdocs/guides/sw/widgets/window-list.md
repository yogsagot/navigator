<!-- source: 4d80a046ef86 -->
# WindowList

Orodha ambayo safu zake ni madirisha: `TWindowList` ya DOS Navigator, orodha iliyo ndani ya [Kidhibiti cha madirisha](window-manager-dialog.md). Kila safu ni namba ya dirisha na `list_name()` yake; kishale kiko kwenye dirisha la kushughulikiwa, kwa hiyo hakuna orodha sambamba inayohitaji kuwekwa sawa nayo.

![Orodha ya madirisha matatu katika kisanduku cha mazungumzo, kila moja na namba yake](../../en/widgets/shots/window-list.svg)

## Katika markup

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

Orodha hujazwa kutoka Python: `dialog.windows.show(desktop.windows())`.

## Katika Python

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

`show(windows)` huyaorodhesha, ikiuliza kila dirisha jipya `list_name()` yake mara moja; dirisha ambalo jina lake ni tupu huachwa nje. `selected` ni dirisha lililo chini ya kishale.

## Sifa

`WindowList` ni [ListViewer](list-viewer.md); `items` zake ni madirisha.

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `items` | `[]` | Madirisha yaliyoorodheshwa; huwekwa kupitia `show()`. |
| `cursor` | `0` | Safu ambayo kishale kiko juu yake. |
| `selected` | | Dirisha lililo chini ya kishale, au None. |

## Matukio na vitufe

| Kitufe | Hufanya nini |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Husogeza kishale |
| Enter, kubofya mara mbili | Hutoa `ChosenEvent`, `node` yake ikiwa dirisha |
| 1 .. 9 | Huchagua dirisha la namba hiyo moja kwa moja |

## Tazama pia

- [`WindowList` katika marejeo ya maktaba](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Madirisha na menyu](../10-windows-and-menus.md)
