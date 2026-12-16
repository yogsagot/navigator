<!-- source: 7ab097e11283 -->
# Window

Врамен прозорец на [Desktop](desktop.md) што корисникот може да го влече, да му ја менува големината, да го зголемува
и да го затвора: `TWindow` на Turbo Vision. Прозорците се преклопуваат; горниот е активен и ја има тастатурата.

![Прозорец со наслов „Bookmarks“ што содржи листа](../../en/widgets/shots/window.svg)

## Во јазикот за означување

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

Правоаголникот е состојба: влечењето, менувањето на големината и зголемувањето ги доделуваат `x`, `y`, `width` и
`height`, па дајте им почетни вредности со `=`, никогаш со врзување.

## Во Python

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

Прозорецот се прикажува така што се отвора на работна површина, која го нумерира, го става најгоре и му ја дава
тастатурата:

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

| Својство | Основно | Што е |
|---|---|---|
| `title` | `""` | Се прикажува центрирано на горниот раб. |
| `number` | `0` | Неговото место во Win+1 .. Win+9 и во лентата со прозорци; го дава работната површина. |
| `closable` | `True` | Дали иконата `[■]` се црта и го затвора. |
| `zoomable` | `True` | Дали иконата `[↑]` се црта и дали двоен клик на насловот зголемува. |
| `resizable` | `True` | Дали долниот десен агол е рачка. |
| `tileable` | `True` | Дали *Прозорец > Поплочи* и *Каскада* го распоредуваат. |
| `min_width`, `min_height` | `16`, `6` | Најмалото до кое може да го смали менувањето на големината. |
| `zoomed` | `False` | Ја пополнува целата работна површина; се менува со `toggle_zoom()`, никогаш не се врзува. |
| `first_focus` | `None` | Контролата до која оди тастатурата секогаш кога прозорецот ќе стане активен. |
| `local_menu` | `None` | Менито што го отвораат десен клик или Shift+F10 над него; видете [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Што прикажува F1 додека прозорецот е активен. |

Прозорец што има нешто да изгуби враќа `True` од `must_ask()` и прашува во `ask_to_close()`; иконата за затворање,
Ctrl+F4, *Затвори ги сите* и излегувањето минуваат низ нив.

## Тастери

Тастерите на работната површина дејствуваат врз активниот прозорец:

| Тастер | Што прави |
|---|---|
| Ctrl+F5 | Големина и поместување: стрелките поместуваат, Shift+стрелките ја менуваат големината, Enter задржува, Esc поништува |
| Alt+Z | Зголемува, или враќа назад |
| F9, Shift+F9 | Следниот или претходниот прозорец |
| Ctrl+F4 | Затвора |
| Alt+0 | Листата на прозорци ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Прозорецот со тој број |

Влечење на насловот го поместува, влечење на рачката му ја менува големината, клик на `[■]` го затвора.

## Видете исто така

- [`Window` во референцата за библиотеката](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Прозорци и менија](../10-windows-and-menus.md)
