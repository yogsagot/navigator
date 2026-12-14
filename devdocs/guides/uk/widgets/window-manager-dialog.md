<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Вікно > Список* (Alt+0): *Менеджер вікон* DOS Navigator. Він показує вікна [Desktop](desktop.md), верхнє першим, у
[WindowList](window-list.md); OK відповідає вікном під курсором, *Закрити* закриває це вікно, а діалог лишається
відкритим, поки лишаються якісь вікна.

![Менеджер вікон зі списком трьох вікон](../../en/widgets/shots/window-manager-dialog.svg)

Робочий стіл сам відкриває його для команди `WindowManager` (Alt+0, Win+0) і виводить наперед вибране вікно, тож
застосункові зазвичай не потрібно нічого, крім клавіші.

## У розмітці

Документ успадковує його, щоб змінити те, що він каже, або сторінку довідки, яку запитує його кнопка *Довідка*; у
написаній вручну половині список -- це `windows`, а кнопки -- `pick`, `shut`, `abandon` і `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## У Python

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

Запускайте його як будь-який діалог, із завдання, яке запускає обробник, ніколи не очікуючи (await) всередині
обробника:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Властивості

| Назва | Що це |
|---|---|
| `desktop` | Робочий стіл, вікна якого показано; аргумент конструктора. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Знову показати видимі вікна робочого столу, верхнє першим. |
| `accept()` | Вікно під курсором: відповідь діалогу. |
| `close_selected()` | Закрити вікно під курсором, спершу запитавши, якщо треба. |

Це [Dialog](dialog.md) розміром 70 на 14, кожен прямокутник -- як в оригіналі. *Закрити* сіра, поки вікно під
курсором не `closable`, а діалог закривається, коли закривається останнє вікно.

## Клавіші

| Клавіша | Що робить |
|---|---|
| Enter, Alt+K | Відповісти вікном під курсором |
| Alt+L | Закрити це вікно |
| 1 .. 9 | Відповісти вікном із цим номером |
| Esc | Скасувати |
| Alt+H | Довідка: команда `Help` застосунку |

## Див. також

- [`WindowManagerDialog` у довіднику бібліотеки](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Вікна та меню](../10-windows-and-menus.md)
