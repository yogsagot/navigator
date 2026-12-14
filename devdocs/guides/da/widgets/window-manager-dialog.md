<!-- source: 52603f794f43 -->
# WindowManagerDialog

Vindue > Liste (Alt+0): DOS Navigators *Vindueshåndtering*. Den viser vinduerne på et [Desktop](desktop.md), det
øverste først, i en [WindowList](window-list.md); OK svarer med vinduet under markøren, Luk lukker det vindue og
bliver stående, så længe der er nogen tilbage.

![Windows Manager, der viser tre vinduer](../../en/widgets/shots/window-manager-dialog.svg)

Skrivebordet åbner den selv ved kommandoen `WindowManager` (Alt+0, Win+0) og bringer det valgte vindue frem, så et
program normalt ikke behøver mere end tasten.

## I markup

Et dokument afledes af den for at ændre, hvad den siger, eller hvilken hjælpeside dens Hjælp-knap beder om; i den
håndskrevne halvdel er listen `windows` og knapperne `pick`, `shut`, `abandon` og `helper`:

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

Kør den som enhver dialogboks, fra en opgave, som handleren starter, aldrig afventet inde i handleren:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Egenskaber

| Navn | Hvad det er |
|---|---|
| `desktop` | Det skrivebord, hvis vinduer vises; konstruktørens argument. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Vis skrivebordets synlige vinduer igen, det øverste først. |
| `accept()` | Vinduet under markøren: dialogboksens svar. |
| `close_selected()` | Luk vinduet under markøren, og spørg først, hvis det skal. |

Det er en [Dialog](dialog.md) på 70 gange 14, hvert rektangel som originalens. Luk er grå, så længe vinduet under
markøren ikke er `closable`, og dialogboksen lukker, når det sidste vindue gør.

## Taster

| Tast | Hvad den gør |
|---|---|
| Enter, Alt+K | Svar med vinduet under markøren |
| Alt+L | Luk det vindue |
| 1 .. 9 | Svar med vinduet med det nummer |
| Esc | Annuller |
| Alt+H | Hjælp: applikationens kommando `Help` |

## Se også

- [`WindowManagerDialog` i biblioteksreferencen](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Vinduer og menuer](../10-windows-and-menus.md)
