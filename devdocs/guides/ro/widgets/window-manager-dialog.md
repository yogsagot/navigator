<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Fereastră > Listă* (Alt+0): *Manager de ferestre* din DOS Navigator. Listează ferestrele unui [Desktop](desktop.md),
cea de deasupra prima, într-un [WindowList](window-list.md); *OK* răspunde cu fereastra de sub cursor, *Închide* închide
acea fereastră și rămâne deschisă cât timp mai rămâne vreuna.

![Caseta Windows Manager listând trei ferestre](../../en/widgets/shots/window-manager-dialog.svg)

Desktopul o deschide singur pentru comanda `WindowManager` (Alt+0, Win+0) și aduce în față fereastra aleasă, așa că
de obicei o aplicație nu are nevoie de nimic în plus în afară de tastă.

## În marcaj

Un document derivă din ea pentru a schimba ce spune sau ce pagină de ajutor cere butonul ei *Ajutor*; în jumătatea
scrisă manual, lista este `windows`, iar butoanele `pick`, `shut`, `abandon` și `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## În Python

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

Rulați-o ca pe orice casetă de dialog, dintr-un task pe care îl pornește handlerul, niciodată așteptată (await) în
interiorul handlerului:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Proprietăți

| Nume | Ce este |
|---|---|
| `desktop` | Desktopul ale cărui ferestre sunt listate; argumentul constructorului. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Listează din nou ferestrele vizibile ale desktopului, cea de deasupra prima. |
| `accept()` | Fereastra de sub cursor: răspunsul casetei de dialog. |
| `close_selected()` | Închide fereastra de sub cursor, întrebând mai întâi dacă trebuie. |

Este un [Dialog](dialog.md) de 70 pe 14, cu toate dreptunghiurile ca în original. *Închide* apare gri cât timp
fereastra de sub cursor nu este `closable`, iar caseta de dialog se închide când se închide ultima fereastră.

## Taste

| Tastă | Ce face |
|---|---|
| Enter, Alt+K | Răspunde cu fereastra de sub cursor |
| Alt+L | Închide acea fereastră |
| 1 .. 9 | Răspunde cu fereastra cu acel număr |
| Esc | Anulare |
| Alt+H | Ajutor: comanda `Help` a aplicației |

## Vedeți și

- [`WindowManagerDialog` în referința bibliotecii](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Ferestre și meniuri](../10-windows-and-menus.md)
