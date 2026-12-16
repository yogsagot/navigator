<!-- source: 7ab097e11283 -->
# Window

Тирезаи чаҳорчӯбадор дар [Desktop](desktop.md), ки корбар метавонад онро кашад, андозаашро тағйир диҳад, калон кунад
ва пӯшад: `TWindow`-и Turbo Vision. Тирезаҳо якдигарро мепӯшонанд; тирезаи болоӣ фаъол аст ва клавиатураро дорад.

![Тиреза бо унвони «Bookmarks», ки рӯйхатро дар бар мегирад](../../en/widgets/shots/window.svg)

## Дар нишонагузорӣ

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

Росткунҷа ҳолат аст: кашидан, тағйири андоза ва калон кардан ба `x`, `y`, `width` ва `height` қимат таъин мекунанд,
бинобар ин ба онҳо қимати аввалаашонро бо `=` диҳед, ҳеҷ гоҳ пайвастан не.

## Дар Python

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

Тиреза бо кушодан дар мизи корӣ нишон дода мешавад, ки ба он рақам медиҳад, онро ба болои ҳама мегузорад ва
клавиатураро ба он медиҳад:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `title` | `""` | Дар маркази канори боло нишон дода мешавад. |
| `number` | `0` | Ҷои он дар Win+1 .. Win+9 ва навори тирезаҳо; онро мизи корӣ медиҳад. |
| `closable` | `True` | Оё нишонаи `[■]` кашида мешавад ва тирезаро мепӯшад. |
| `zoomable` | `True` | Оё нишонаи `[↑]` кашида мешавад ва ду бор зер кардан дар унвон тирезаро калон мекунад. |
| `resizable` | `True` | Оё гӯшаи рости поён дастаки тағйири андоза аст. |
| `tileable` | `True` | Оё *Тиреза > Паҳлӯ ба паҳлӯ* ва *Зинапоя* онро ҷойгир мекунанд. |
| `min_width`, `min_height` | `16`, `6` | Хурдтарин андозае, ки тағйири андоза ба он оварда метавонад. |
| `zoomed` | `False` | Тамоми мизи кориро пур мекунад; бо `toggle_zoom()` иваз мешавад, ҳеҷ гоҳ пайваст намешавад. |
| `first_focus` | `None` | Унсури идоракуние, ки ҳар бор тиреза фаъол шавад, клавиатура ба он меравад. |
| `local_menu` | `None` | Менюе, ки бо тугмаи рости муш зер кардан ё Shift+F10 болои он кушода мешавад; нигаред [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Он чи F1 нишон медиҳад, то даме ки тиреза фаъол аст. |

Тирезае, ки чизи гумшаванда дорад, аз `must_ask()` `True` бармегардонад ва дар `ask_to_close()` мепурсад; нишонаи
пӯшидан, Ctrl+F4, *Ҳамаро пӯшидан* ва баромадан аз барнома ҳама аз онҳо мегузаранд.

## Тугмаҳо

Тугмаҳои мизи корӣ ба тирезаи фаъол амал мекунанд:

| Тугма | Чӣ мекунад |
|---|---|
| Ctrl+F5 | Андоза ва ҳаракат: тирҳо ҳаракат медиҳанд, Shift+тирҳо андозаро тағйир медиҳанд, Enter нигоҳ медорад, Esc бекор мекунад |
| Alt+Z | Калон мекунад ё бармегардонад |
| F9, Shift+F9 | Тирезаи навбатӣ ё қаблӣ |
| Ctrl+F4 | Мепӯшад |
| Alt+0 | Рӯйхати тирезаҳо ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Тирезаи ҳамон рақам |

Кашидани унвон тирезаро ҳаракат медиҳад, кашидани дастак андозаашро тағйир медиҳад, зер кардан дар `[■]` онро мепӯшад.

## Инчунин нигаред

- [`Window` дар маълумотномаи китобхона](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Тирезаҳо ва менюҳо](../10-windows-and-menus.md)
