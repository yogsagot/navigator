<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Акно > Спіс* (Alt+0): *Кіраўнік вокнаў* з DOS Navigator. Ён паказвае вокны [Desktop](desktop.md), пачынаючы з верхняга, у [WindowList](window-list.md); OK адказвае акном пад курсорам, *Закрыць* закрывае гэтае акно, і дыялог застаецца адкрытым, пакуль вокны яшчэ ёсць.

![Кіраўнік вокнаў (Windows Manager) са спісам з трох вокнаў](../../en/widgets/shots/window-manager-dialog.svg)

Працоўны стол сам адкрывае яго па камандзе `WindowManager` (Alt+0, Win+0) і выносіць наперад выбранае акно, таму праграме звычайна не трэба нічога, акрамя клавішы.

## У разметцы

Дакумент вытворны ад яго, каб змяніць тое, што ён кажа, або старонку дапамогі, якую запытвае яго кнопка *Дапамога*; у напісанай уручную палове спіс — гэта `windows`, а кнопкі — `pick`, `shut`, `abandon` і `helper`:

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

Запускайце яго як любы дыялог, з задачы, якую запускае апрацоўшчык, ніколі не чакаючы (await) унутры апрацоўшчыка:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Уласцівасці

| Імя | Што гэта |
|---|---|
| `desktop` | Працоўны стол, вокны якога паказваюцца; аргумент канструктара. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Зноў паказаць бачныя вокны працоўнага стала, пачынаючы з верхняга. |
| `accept()` | Акно пад курсорам: адказ дыялога. |
| `close_selected()` | Закрыць акно пад курсорам, спачатку спытаўшы, калі гэта трэба. |

Гэта [Dialog](dialog.md) памерам 70 на 14, кожны прамавугольнік — як у арыгінале. *Закрыць* шэрая, пакуль акно пад курсорам не `closable`, а дыялог закрываецца, калі закрываецца апошняе акно.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Enter, Alt+K | Адказаць акном пад курсорам |
| Alt+L | Закрыць гэтае акно |
| 1 .. 9 | Адказаць акном з гэтым нумарам |
| Esc | Скасаваць |
| Alt+H | Дапамога: каманда праграмы `Help` |

## Глядзіце таксама

- [`WindowManagerDialog` у даведніку па бібліятэцы](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Вокны і меню](../10-windows-and-menus.md)
