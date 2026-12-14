<!-- source: 7ab097e11283 -->
# Window

Прозорец с рамка на [Desktop](desktop.md), който потребителят може да влачи, преоразмерява, увеличава и затваря:
`TWindow` на Turbo Vision. Прозорците се застъпват; най-горният е активен и има клавиатурата.

![Прозорец със заглавие „Bookmarks“, съдържащ списък](../../en/widgets/shots/window.svg)

## В маркирането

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

Правоъгълникът е състояние: влаченето, преоразмеряването и увеличаването задават `x`, `y`, `width` и `height`, така
че им давайте начални стойности с `=`, никога с обвързване.

## В Python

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

Прозорецът се показва, като се отвори на работен плот, който го номерира, поставя го най-отгоре и му дава
клавиатурата:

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

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `title` | `""` | Показва се центрирано на горния ръб. |
| `number` | `0` | Мястото му в Win+1 .. Win+9 и в лентата с прозорци; дава го работният плот. |
| `closable` | `True` | Дали иконата `[■]` се рисува и го затваря. |
| `zoomable` | `True` | Дали иконата `[↑]` се рисува и двойно щракване върху заглавието го увеличава. |
| `resizable` | `True` | Дали долният десен ъгъл е дръжка. |
| `tileable` | `True` | Дали *Прозорец > Плочки* и *Каскада* го подреждат. |
| `min_width`, `min_height` | `16`, `6` | Най-малкият размер, до който може да го смали преоразмеряване. |
| `zoomed` | `False` | Запълва целия работен плот; превключва се с `toggle_zoom()`, никога не се обвързва. |
| `first_focus` | `None` | Контролата, към която отива клавиатурата всеки път, когато прозорецът стане активен. |
| `local_menu` | `None` | Менюто, което щракване с десния бутон или Shift+F10 отваря върху него; вижте [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Какво показва F1, докато е активен. |

Прозорец, който има какво да загуби, връща `True` от `must_ask()` и пита в `ask_to_close()`; иконата за затваряне,
Ctrl+F4, *Затваряне на всички* и изходът от програмата минават през тях.

## Клавиши

Клавишите на работния плот действат върху активния прозорец:

| Клавиш | Какво прави |
|---|---|
| Ctrl+F5 | Размер и преместване: стрелките местят, Shift+стрелките преоразмеряват, Enter запазва, Esc отменя |
| Alt+Z | Увеличава или връща обратно |
| F9, Shift+F9 | Следващият или предишният прозорец |
| Ctrl+F4 | Затваря |
| Alt+0 | Списъкът с прозорци ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Прозорецът с този номер |

Влачене на заглавието го мести, влачене на дръжката го преоразмерява, щракване върху `[■]` го затваря.

## Вижте също

- [`Window` в справочника на библиотеката](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Прозорци и менюта](../10-windows-and-menus.md)
