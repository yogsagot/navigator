<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Прозор > Списак* (Alt+0): *Управник прозора* из DOS Navigator-а. Приказује прозоре радне површи
([Desktop](desktop.md)), горњи први, у [WindowList](window-list.md); OK одговара прозором под курсором, *Затвори*
затвара тај прозор и остаје отворен док год их има.

![Управник прозора са три прозора на списку](../../en/widgets/shots/window-manager-dialog.svg)

Радна површ га сама отвара на наредбу `WindowManager` (Alt+0, Win+0) и доводи напред изабрани прозор, па апликацији
обично не треба ништа више од тастера.

## У означавању

Документ се изводи из њега да би променио шта он каже или коју страницу помоћи тражи његово дугме *Помоћ*; у ручно
писаној половини списак је `windows`, а дугмад `pick`, `shut`, `abandon` и `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## У Python-у

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

Покрените га као сваки дијалог, из задатка који руковалац покрене, никада са await унутар руковаоца:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Својства

| Име | Шта је |
|---|---|
| `desktop` | Радна површ чији се прозори приказују; аргумент конструктора. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Поново приказује видљиве прозоре радне површи, горњи први. |
| `accept()` | Прозор под курсором: одговор дијалога. |
| `close_selected()` | Затвара прозор под курсором, пре тога питајући ако мора. |

То је [Dialog](dialog.md) величине 70 са 14, сваки правоугаоник као у оригиналу. *Затвори* је засивљено док прозор
под курсором није `closable`, а дијалог се затвара када се затвори последњи прозор.

## Тастери

| Тастер | Шта ради |
|---|---|
| Enter, Alt+K | Одговара прозором под курсором |
| Alt+L | Затвара тај прозор |
| 1 .. 9 | Одговара прозором са тим бројем |
| Esc | Отказује |
| Alt+H | Помоћ: наредба `Help` апликације |

## Видети такође

- [`WindowManagerDialog` у референтном приручнику библиотеке](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Прозори и менији](../10-windows-and-menus.md)
