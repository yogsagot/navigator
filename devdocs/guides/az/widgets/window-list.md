<!-- source: 4d80a046ef86 -->
# WindowList

Sətirləri pəncərələr olan siyahı: DOS Navigator-un `TWindowList`-i, [Pəncərə meneceri](window-manager-dialog.md) daxilindəki siyahı. Hər sətir pəncərənin nömrəsi və onun `list_name()`-idir; kursor üzərində əməliyyat aparılacaq pəncərədədir, ona görə ayaqlaşdırılmalı paralel siyahı saxlanmır.

![Dialoqda hər biri nömrəsi ilə üç pəncərənin siyahısı](../../en/widgets/shots/window-list.svg)

## Nişanlamada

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

Siyahı Python-dan doldurulur: `dialog.windows.show(desktop.windows())`.

## Python-da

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

`show(windows)` onları siyahıya salır, hər yeni pəncərədən onun `list_name()`-ini bir dəfə soruşur; adı boş olan pəncərə buraxılır. `selected` kursorun altındakı pəncərədir.

## Xassələr

`WindowList` bir [ListViewer](list-viewer.md)-dir; onun `items`-i pəncərələrdir.

| Xassə | Standart | Nədir |
|---|---|---|
| `items` | `[]` | Siyahıdakı pəncərələr; `show()` vasitəsilə təyin olunur. |
| `cursor` | `0` | Kursorun durduğu sətir. |
| `selected` | | Kursorun altındakı pəncərə və ya None. |

## Hadisələr və düymələr

| Düymə | Nə edir |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Kursoru hərəkət etdirir |
| Enter, cüt klik | `node`-u pəncərə olan `ChosenEvent` göndərir |
| 1 .. 9 | Həmin nömrəli pəncərəni dərhal seçir |

## Həmçinin baxın

- [`WindowList` kitabxana arayışında](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Pəncərələr və menyular](../10-windows-and-menus.md)
