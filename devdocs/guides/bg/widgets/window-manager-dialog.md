<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Прозорец > Списък* (Alt+0): *Диспечер на прозорци* на DOS Navigator. Показва прозорците на [Desktop](desktop.md),
най-горният първи, в [WindowList](window-list.md); OK отговаря с прозореца под курсора, Затваряне затваря този
прозорец и остава отворен, докато има останали.

![Диспечерът на прозорци, показващ три прозореца](../../en/widgets/shots/window-manager-dialog.svg)

Работният плот сам го отваря за командата `WindowManager` (Alt+0, Win+0) и извежда отпред избрания прозорец, така
че на приложението обикновено не му трябва нищо повече от клавиша.

## В маркирането

Документ наследява от него, за да промени какво казва или коя страница от помощта иска бутонът му Помощ; в ръчно
написаната половина списъкът е `windows`, а бутоните са `pick`, `shut`, `abandon` и `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## В Python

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

Изпълнявайте го като всеки диалогов прозорец, от задача, която обработчикът стартира, никога изчаквано в самия
обработчик:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Свойства

| Име | Какво е |
|---|---|
| `desktop` | Работният плот, чиито прозорци се показват; аргументът на конструктора. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Показва отново видимите прозорци на работния плот, най-горният първи. |
| `accept()` | Прозорецът под курсора: отговорът на диалоговия прозорец. |
| `close_selected()` | Затваря прозореца под курсора, като първо пита, ако трябва. |

Това е [Dialog](dialog.md) с размер 70 на 14, всеки правоъгълник е като в оригинала. Затваряне е сиво, докато
прозорецът под курсора не е `closable`, а диалоговият прозорец се затваря, когато се затвори последният прозорец.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Enter, Alt+K | Отговаря с прозореца под курсора |
| Alt+L | Затваря този прозорец |
| 1 .. 9 | Отговаря с прозореца с този номер |
| Esc | Отказ |
| Alt+H | Помощ: командата `Help` на приложението |

## Вижте също

- [`WindowManagerDialog` в справочника на библиотеката](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Прозорци и менюта](../10-windows-and-menus.md)
