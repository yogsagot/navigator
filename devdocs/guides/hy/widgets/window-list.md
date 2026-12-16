<!-- source: 4d80a046ef86 -->
# WindowList

Ցուցակ, որի շարքերը պատուհաններ են. DOS Navigator-ի `TWindowList` դասը, [Պատուհանների կառավարչի](window-manager-dialog.md) ներսի ցուցակը։ Յուրաքանչյուր շարք պատուհանի համարն է և նրա `list_name()`-ը. կուրսորը այն պատուհանի վրա է, որի հետ պետք է գործել, այնպես որ ոչ մի զուգահեռ ցուցակ համաքայլ պահելու կարիք չկա։

![Երեք պատուհանի ցուցակ երկխոսության պատուհանում, յուրաքանչյուրը՝ իր համարով](../../en/widgets/shots/window-list.svg)

## Նշագրման մեջ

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

Ցուցակը լրացվում է Python-ից. `dialog.windows.show(desktop.windows())`։

## Python-ում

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

`show(windows)`-ը ցուցակագրում է դրանք՝ յուրաքանչյուր նոր պատուհանից մեկ անգամ հարցնելով նրա `list_name()`-ը. այն պատուհանը, որի անունը դատարկ է, բաց է թողնվում։ `selected`-ը կուրսորի տակի պատուհանն է։

## Հատկություններ

`WindowList`-ը [ListViewer](list-viewer.md) է. նրա `items`-ը պատուհաններն են։

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `items` | `[]` | Ցուցակի պատուհանները. նշանակվում են `show()`-ի միջոցով։ |
| `cursor` | `0` | Շարքը, որի վրա է կուրսորը։ |
| `selected` | | Կուրսորի տակի պատուհանը, կամ None։ |

## Իրադարձություններ և ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Տեղափոխել կուրսորը |
| Enter, կրկնակի սեղմում | Արձակել `ChosenEvent`, որի `node`-ը պատուհանն է |
| 1 .. 9 | Անմիջապես ընտրել այդ համարով պատուհանը |

## Տե՛ս նաև

- [`WindowList` գրադարանի տեղեկատուում](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Պատուհաններ և մենյուներ](../10-windows-and-menus.md)
