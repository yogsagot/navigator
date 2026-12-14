<!-- source: 7ab097e11283 -->
# Window

Вікно в рамці на [Desktop](desktop.md), яке користувач може перетягувати, змінювати його розмір, розгортати й закривати: `TWindow` з Turbo Vision. Вікна перекриваються; верхнє активне й має клавіатуру.

![Вікно із заголовком "Bookmarks", що містить список](../../en/widgets/shots/window.svg)

## У розмітці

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

Прямокутник — це стан: перетягування, зміна розміру й розгортання присвоюють `x`, `y`, `width` і `height`, тож давайте їм початкові значення через `=`, ніколи не прив'язкою.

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

Вікно показується відкриттям на робочому столі, який його нумерує, ставить нагору й віддає йому клавіатуру:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `title` | `""` | Показується посередині верхнього краю. |
| `number` | `0` | Його місце в Win+1 .. Win+9 і на смузі вікон; його дає робочий стіл. |
| `closable` | `True` | Чи малюється значок `[■]` і чи закриває він вікно. |
| `zoomable` | `True` | Чи малюється значок `[↑]` і чи розгортає вікно подвійне клацання заголовка. |
| `resizable` | `True` | Чи є правий нижній кут ручкою зміни розміру. |
| `tileable` | `True` | Чи впорядковують його *Вікно > Мозаїка* і *Каскад*. |
| `min_width`, `min_height` | `16`, `6` | Найменший розмір, до якого його може зменшити зміна розміру. |
| `zoomed` | `False` | Заповнює весь робочий стіл; перемикається `toggle_zoom()`, ніколи не прив'язується. |
| `first_focus` | `None` | Елемент керування, на який переходить клавіатура щоразу, коли вікно стає активним. |
| `local_menu` | `None` | Меню, яке відкриває над ним клацання правою кнопкою або Shift+F10; див. [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Що показує F1, поки вікно активне. |

Вікно, якому є що втратити, повертає `True` з `must_ask()` і запитує в `ask_to_close()`; через них проходять значок закриття, Ctrl+F4, *Закрити всі* і вихід із програми.

## Клавіші

Клавіші робочого столу діють на активне вікно:

| Клавіша | Що робить |
|---|---|
| Ctrl+F5 | Розмір і переміщення: стрілки переміщують, Shift+стрілки змінюють розмір, Enter зберігає, Esc скасовує |
| Alt+Z | Розгорнути або повернути назад |
| F9, Shift+F9 | Наступне або попереднє вікно |
| Ctrl+F4 | Закрити |
| Alt+0 | Список вікон ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Вікно з цим номером |

Перетягування заголовка переміщує вікно, перетягування ручки змінює його розмір, клацання `[■]` закриває його.

## Див. також

- [`Window` у довіднику бібліотеки](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Вікна та меню](../10-windows-and-menus.md)
