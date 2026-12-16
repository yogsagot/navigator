<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Прозорец > Листа* (Alt+0): *Управувач со прозорци* на DOS Navigator. Ги листа прозорците на [Desktop](desktop.md),
најгорниот прв, во [WindowList](window-list.md); OK одговара со прозорецот под курсорот, *Затвори* го затвора тој
прозорец и останува отворен додека има преостанати прозорци.

![Управувачот со прозорци ги листа трите прозорци](../../en/widgets/shots/window-manager-dialog.svg)

Работната површина сама го отвора за командата `WindowManager` (Alt+0, Win+0) и го носи напред избраниот прозорец,
па на апликацијата обично не ѝ треба ништо повеќе од тастерот.

## Во јазикот за означување

Документ произлегува од него за да смени што пишува или која страница на помошта ја бара неговото копче *Помош*; во
рачно напишаната половина листата е `windows`, а копчињата `pick`, `shut`, `abandon` и `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Во Python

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

Извршете го како секој дијалог, од задача што ракувачот ја стартува, никогаш не чекајте го внатре во ракувачот:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Својства

| Име | Што е |
|---|---|
| `desktop` | Работната површина чиишто прозорци се листаат; аргументот на конструкторот. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Повторно ги листа видливите прозорци на работната површина, најгорниот прв. |
| `accept()` | Прозорецот под курсорот: одговорот на дијалогот. |
| `close_selected()` | Го затвора прозорецот под курсорот, прашувајќи претходно ако мора. |

Тоа е [Dialog](dialog.md) од 70 на 14, со секој правоаголник од оригиналот. *Затвори* е сиво додека прозорецот под
курсорот не е `closable`, а дијалогот се затвора кога ќе се затвори последниот прозорец.

## Тастери

| Тастер | Што прави |
|---|---|
| Enter, Alt+K | Одговара со прозорецот под курсорот |
| Alt+L | Го затвора тој прозорец |
| 1 .. 9 | Одговара со прозорецот со тој број |
| Esc | Откажува |
| Alt+H | Помош: командата `Help` на апликацијата |

## Видете исто така

- [`WindowManagerDialog` во референцата за библиотеката](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Прозорци и менија](../10-windows-and-menus.md)
