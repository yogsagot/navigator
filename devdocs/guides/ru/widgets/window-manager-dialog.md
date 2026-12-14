<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Окна > Список* (Alt+0): *Менеджер окон* DOS Navigator. Он перечисляет окна [Desktop](desktop.md), верхнее первым,
в [WindowList](window-list.md); OK отвечает окном под курсором, *Закрыть* закрывает это окно, и диалог остаётся
открытым, пока окна ещё есть.

![Менеджер окон со списком трёх окон](../../en/widgets/shots/window-manager-dialog.svg)

Рабочий стол сам открывает его для команды `WindowManager` (Alt+0, Win+0) и выводит вперёд выбранное окно, так что
приложению обычно не нужно ничего, кроме клавиши.

## В разметке

Документ наследуется от него, чтобы изменить то, что он говорит, или страницу справки, которую запрашивает его кнопка
*Помощь*; в написанной вручную половине список -- это `windows`, а кнопки -- `pick`, `shut`, `abandon` и `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## На Python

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

Запускайте его как любой диалог, из задачи, которую запускает обработчик, а не ожидайте внутри обработчика:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Свойства

| Имя | Что это |
|---|---|
| `desktop` | Рабочий стол, чьи окна перечисляются; аргумент конструктора. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Заново перечислить видимые окна рабочего стола, верхнее первым. |
| `accept()` | Окно под курсором: ответ диалога. |
| `close_selected()` | Закрыть окно под курсором, сначала спросив, если нужно. |

Это [Dialog](dialog.md) размером 70 на 14, все прямоугольники которого взяты из оригинала. Кнопка *Закрыть* серая, пока окно
под курсором не `closable`, а диалог закрывается, когда закрывается последнее окно.

## Клавиши

| Клавиша | Что делает |
|---|---|
| Enter, Alt+K | Ответить окном под курсором |
| Alt+L | Закрыть это окно |
| 1 .. 9 | Ответить окном с этим номером |
| Esc | Отмена |
| Alt+H | Справка: команда `Help` приложения |

## См. также

- [`WindowManagerDialog` в справочнике по библиотеке](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Окна и меню](../10-windows-and-menus.md)
