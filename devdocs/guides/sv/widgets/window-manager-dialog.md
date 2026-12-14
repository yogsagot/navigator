<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Fönster > Lista* (Alt+0): DOS Navigators *Fönsterhanterare*. Den listar fönstren på ett [Desktop](desktop.md), det
översta först, i en [WindowList](window-list.md); OK svarar med fönstret under markören, *Stäng* stänger det fönstret
och står kvar så länge det finns några kvar.

![Fönsterhanteraren som listar tre fönster](../../en/widgets/shots/window-manager-dialog.svg)

Skrivbordet öppnar den självt för kommandot `WindowManager` (Alt+0, Win+0) och tar fram det valda fönstret, så ett
program behöver oftast inget mer än tangenten.

## I märkspråket

Ett dokument härleds från den för att ändra vad den säger eller vilken hjälpsida dess Hjälp-knapp begär; i den
handskrivna halvan är listan `windows` och knapparna `pick`, `shut`, `abandon` och `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## I Python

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

Kör den som vilken dialogruta som helst, från en uppgift som hanteraren startar, aldrig inväntad inuti hanteraren:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Egenskaper

| Namn | Vad det är |
|---|---|
| `desktop` | Skrivbordet vars fönster listas; konstruktorns argument. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Lista skrivbordets synliga fönster igen, det översta först. |
| `accept()` | Fönstret under markören: dialogrutans svar. |
| `close_selected()` | Stäng fönstret under markören, och fråga först om det måste. |

Den är en [Dialog](dialog.md) på 70 gånger 14, varje rektangel originalets. *Stäng* är gråad medan fönstret under
markören inte är `closable`, och dialogrutan stängs när det sista fönstret stängs.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Enter, Alt+K | Svara med fönstret under markören |
| Alt+L | Stäng det fönstret |
| 1 .. 9 | Svara med fönstret med det numret |
| Esc | Avbryt |
| Alt+H | Hjälp: programmets kommando `Help` |

## Se även

- [`WindowManagerDialog` i biblioteksreferensen](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Fönster och menyer](../10-windows-and-menus.md)
