<!-- source: 7ab097e11283 -->
# Window

Окно в рамке на [Desktop](desktop.md), которое пользователь может перетаскивать, менять в размере, распахивать и
закрывать: `TWindow` из Turbo Vision. Окна перекрываются; верхнее активно, и клавиатура у него.

![Окно с заголовком «Bookmarks», в котором список](../../en/widgets/shots/window.svg)

## В разметке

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

Прямоугольник окна — это состояние: перетаскивание, изменение размера и распахивание присваивают `x`, `y`, `width` и
`height`, поэтому задавайте им начальные значения через `=`, но никогда не привязкой.

## На Python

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

Окно показывают, открывая его на рабочем столе, который нумерует его, ставит наверх и отдаёт ему клавиатуру:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `title` | `""` | Показывается по центру верхней кромки. |
| `number` | `0` | Его место среди Win+1 .. Win+9 и в полосе окон; его даёт рабочий стол. |
| `closable` | `True` | Рисуется ли значок `[■]` и закрывает ли он окно. |
| `zoomable` | `True` | Рисуется ли значок `[↑]` и распахивает ли окно двойной щелчок по заголовку. |
| `resizable` | `True` | Служит ли нижний правый угол захватом для изменения размера. |
| `tileable` | `True` | Расставляют ли его *Окна > Уложить черепицей* и *Каскад*. |
| `min_width`, `min_height` | `16`, `6` | Наименьший размер, до которого его можно уменьшить. |
| `zoomed` | `False` | Заполняет ли оно весь рабочий стол; переключается `toggle_zoom()`, никогда не привязывается. |
| `first_focus` | `None` | Элемент управления, к которому переходит клавиатура всякий раз, когда окно становится активным. |
| `local_menu` | `None` | Меню, которое открывают над ним правый щелчок или Shift+F10; см. [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Что показывает F1, пока окно активно. |

Окно, которому есть что терять, возвращает `True` из `must_ask()` и спрашивает в `ask_to_close()`; через них проходят
значок закрытия, Ctrl+F4, *Закрыть все* и выход из программы.

## Клавиши

Клавиши рабочего стола действуют на активное окно:

| Клавиша | Что делает |
|---|---|
| Ctrl+F5 | Размер и положение: стрелки перемещают, Shift+стрелки меняют размер, Enter сохраняет, Esc отменяет |
| Alt+Z | Распахнуть или вернуть обратно |
| F9, Shift+F9 | Следующее или предыдущее окно |
| Ctrl+F4 | Закрыть |
| Alt+0 | Список окон ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Окно с этим номером |

Перетаскивание за заголовок перемещает окно, перетаскивание за захват меняет его размер, щелчок по `[■]` закрывает его.

## См. также

- [`Window` в справочнике по библиотеке](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Окна и меню](../10-windows-and-menus.md)
