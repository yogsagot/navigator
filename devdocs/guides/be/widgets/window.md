<!-- source: 7ab097e11283 -->
# Window

Акно ў рамцы на [Desktop](desktop.md), якое карыстальнік можа перацягваць, змяняць у памеры, разгортваць і
закрываць: `TWindow` з Turbo Vision. Вокны перакрываюць адно аднаго; верхняе акно актыўнае і мае клавіятуру.

![Акно з загалоўкам «Bookmarks», у якім ляжыць спіс](../../en/widgets/shots/window.svg)

## У разметцы

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

Прамавугольнік — гэта стан: перацягванне, змена памеру і разгортванне прысвойваюць `x`, `y`, `width` і `height`,
таму давайце ім пачатковыя значэнні праз `=`, ніколі не прывязку.

## У Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Акно паказваецца адкрыццём на працоўным стале, які дае яму нумар, ставіць яго наверх і дае яму клавіятуру:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `title` | `""` | Паказваецца па цэнтры верхняга краю. |
| `number` | `0` | Яго месца ў Win+1 .. Win+9 і ў палосцы вокнаў; яго дае працоўны стол. |
| `closable` | `True` | Ці малюецца значок `[■]` і ці закрывае ён акно. |
| `zoomable` | `True` | Ці малюецца значок `[↑]` і ці разгортвае акно падвойная пстрычка па загалоўку. |
| `resizable` | `True` | Ці з'яўляецца правы ніжні вугал ручкай для змены памеру. |
| `tileable` | `True` | Ці расстаўляюць яго *Акно > Пліткай* і *Каскадам*. |
| `min_width`, `min_height` | `16`, `6` | Найменшы памер, да якога яго можна паменшыць. |
| `zoomed` | `False` | Ці запаўняе яно ўвесь працоўны стол; пераключаецца праз `toggle_zoom()`, ніколі не прывязваецца. |
| `first_focus` | `None` | Элемент кіравання, да якога трапляе клавіятура кожны раз, калі акно становіцца актыўным. |
| `local_menu` | `None` | Меню, якое адкрываюць над ім правая пстрычка або Shift+F10; гл. [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Што паказвае F1, пакуль яно актыўнае. |

Акно, якое можа нешта страціць, вяртае `True` з `must_ask()` і пытаецца ў `ask_to_close()`; праз іх праходзяць
значок закрыцця, Ctrl+F4, *Закрыць усе* і выхад з праграмы.

## Клавішы

Клавішы працоўнага стала дзейнічаюць на актыўнае акно:

| Клавіша | Што яна робіць |
|---|---|
| Ctrl+F5 | Памер і перамяшчэнне: стрэлкі перамяшчаюць, Shift+стрэлкі мяняюць памер, Enter захоўвае, Esc адмяняе |
| Alt+Z | Разгарнуць або вярнуць назад |
| F9, Shift+F9 | Наступнае або папярэдняе акно |
| Ctrl+F4 | Закрыць |
| Alt+0 | Спіс вокнаў ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Акно з гэтым нумарам |

Перацягванне за загаловак перамяшчае акно, перацягванне за ручку змяняе яго памер, пстрычка па `[■]` закрывае яго.

## Глядзіце таксама

- [`Window` у даведніку па бібліятэцы](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Вокны і меню](../10-windows-and-menus.md)
