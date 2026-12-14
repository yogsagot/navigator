<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Okno > Lista* (Alt+0): *Menedżer okien* DOS Navigatora. Wyświetla okna [Desktop](desktop.md), od tego na wierzchu,
w [WindowList](window-list.md); OK odpowiada oknem pod kursorem, Zamknij zamyka to okno i pozostaje otwarte, dopóki
zostało jakieś okno.

![Windows Manager z listą trzech okien](../../en/widgets/shots/window-manager-dialog.svg)

Pulpit sam go otwiera dla polecenia `WindowManager` (Alt+0, Win+0) i przenosi wybrane okno na wierzch, więc aplikacji
zwykle nie potrzeba nic więcej niż klawisza.

## W znacznikach

Dokument dziedziczy z niego, żeby zmienić to, co mówi, albo to, o którą stronę pomocy prosi jego przycisk Pomoc; w
ręcznie pisanej połowie lista to `windows`, a przyciski to `pick`, `shut`, `abandon` i `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## W Pythonie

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

Uruchamia się go jak każde okno dialogowe, z zadania, które uruchamia procedura obsługi, nigdy nie czekając na nie
wewnątrz procedury obsługi:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Właściwości

| Nazwa | Co to jest |
|---|---|
| `desktop` | Pulpit, którego okna są wyświetlane; argument konstruktora. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Ponownie wyświetla widoczne okna pulpitu, od tego na wierzchu. |
| `accept()` | Okno pod kursorem: odpowiedź okna dialogowego. |
| `close_selected()` | Zamyka okno pod kursorem, w razie potrzeby najpierw pytając. |

To [Dialog](dialog.md) o wymiarach 70 na 14, z każdym prostokątem jak w oryginale. Zamknij jest wyszarzony, dopóki
okno pod kursorem nie jest `closable`, a okno dialogowe zamyka się, gdy zamyka się ostatnie okno.

## Klawisze

| Klawisz | Co robi |
|---|---|
| Enter, Alt+K | Odpowiada oknem pod kursorem |
| Alt+L | Zamyka to okno |
| 1 .. 9 | Odpowiada oknem o tym numerze |
| Esc | Anuluje |
| Alt+H | Pomoc: polecenie `Help` aplikacji |

## Zobacz też

- [`WindowManagerDialog` w dokumentacji biblioteki](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Okna i menu](../10-windows-and-menus.md)
