<!-- source: 7ab097e11283 -->
# Window

Уоквирен прозор на [Desktop](desktop.md)-у који корисник може да превлачи, мења му величину, увећава и затвара:
Turbo Vision-ов `TWindow`. Прозори се преклапају; горњи је активан и има тастатуру.

![Прозор насловљен „Bookmarks“ који садржи списак](../../en/widgets/shots/window.svg)

## У означавању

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

Правоугаоник је стање: превлачење, промена величине и увећање додељују `x`, `y`, `width` и `height`, па им дајте
почетне вредности са `=`, никада везивањем.

## У Python-у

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

Прозор се приказује отварањем на радној површи, која му додељује број, ставља га на врх и даје му тастатуру:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `title` | `""` | Приказује се центрирано на горњој ивици. |
| `number` | `0` | Његово место у Win+1 .. Win+9 и на траци прозора; додељује га радна површ. |
| `closable` | `True` | Да ли се исцртава иконица `[■]` и да ли га затвара. |
| `zoomable` | `True` | Да ли се исцртава иконица `[↑]` и да ли двоклик на наслов увећава. |
| `resizable` | `True` | Да ли је доњи десни угао ручица за промену величине. |
| `tileable` | `True` | Да ли га *Прозор > Поплочај* и *Каскадно* распоређују. |
| `min_width`, `min_height` | `16`, `6` | Најмања величина на коју га промена величине може свести. |
| `zoomed` | `False` | Испуњава целу радну површ; мења га `toggle_zoom()`, никада се не везује. |
| `first_focus` | `None` | Контрола у коју тастатура иде кад год прозор постане активан. |
| `local_menu` | `None` | Мени који десни клик или Shift+F10 отвара изнад њега; видети [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Шта F1 приказује док је прозор активан. |

Прозор који има шта да изгуби враћа `True` из `must_ask()` и пита у `ask_to_close()`; иконица за затварање,
Ctrl+F4, *Затвори све* и излазак из програма пролазе кроз њих.

## Тастери

Тастери радне површи делују на активни прозор:

| Тастер | Шта ради |
|---|---|
| Ctrl+F5 | Величина и положај: стрелице померају, Shift+стрелице мењају величину, Enter задржава, Esc поништава |
| Alt+Z | Увећава, или враћа назад |
| F9, Shift+F9 | Следећи или претходни прозор |
| Ctrl+F4 | Затвара |
| Alt+0 | Списак прозора ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Прозор с тим бројем |

Превлачење наслова га помера, превлачење ручице мења му величину, клик на `[■]` га затвара.

## Видети такође

- [`Window` у референтном приручнику библиотеке](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Прозори и менији](../10-windows-and-menus.md)
