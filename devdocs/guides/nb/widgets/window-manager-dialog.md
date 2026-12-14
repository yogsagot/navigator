<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Vindu > Liste* (Alt+0): DOS Navigators *Vindusbehandler*. Den viser vinduene på et [Desktop](desktop.md), det øverste først, i en [WindowList](window-list.md); OK svarer med vinduet under markøren, Lukk lukker det vinduet og blir stående så lenge det er noen igjen.

![Vindusbehandleren med tre vinduer i listen](../../en/widgets/shots/window-manager-dialog.svg)

Skrivebordet åpner den selv for kommandoen `WindowManager` (Alt+0, Win+0) og henter frem vinduet som blir valgt, så et program trenger vanligvis ikke noe mer enn tasten.

## I markering

Et dokument arver fra den for å endre hva den sier eller hvilken hjelpeside Hjelp-knappen ber om; i den håndskrevne halvdelen er listen `windows` og knappene `pick`, `shut`, `abandon` og `helper`:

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

Kjør den som enhver dialogboks, fra en oppgave behandleren starter, aldri med await inne i behandleren:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Egenskaper

| Navn | Hva det er |
|---|---|
| `desktop` | Skrivebordet der vinduene vises; konstruktørens argument. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Vis skrivebordets synlige vinduer på nytt, det øverste først. |
| `accept()` | Vinduet under markøren: dialogboksens svar. |
| `close_selected()` | Lukk vinduet under markøren, og spør først hvis det må. |

Den er en [Dialog](dialog.md) på 70 ganger 14, med hvert rektangel som i originalen. Lukk er grå så lenge vinduet under markøren ikke er `closable`, og dialogboksen lukkes når det siste vinduet gjør det.

## Taster

| Tast | Hva den gjør |
|---|---|
| Enter, Alt+K | Svar med vinduet under markøren |
| Alt+L | Lukk det vinduet |
| 1 .. 9 | Svar med vinduet med det nummeret |
| Esc | Avbryt |
| Alt+H | Hjelp: programmets `Help`-kommando |

## Se også

- [`WindowManagerDialog` i bibliotekreferansen](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Vinduer og menyer](../10-windows-and-menus.md)
