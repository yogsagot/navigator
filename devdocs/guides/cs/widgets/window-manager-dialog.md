<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Okno > Seznam* (Alt+0): *Správce oken* z DOS Navigatoru. Vypisuje okna [Desktop](desktop.md), horní první, v
[WindowList](window-list.md); OK odpoví oknem pod kurzorem, Close toto okno zavře a dialogové okno zůstane otevřené,
dokud nějaká okna zbývají.

![Správce oken (Windows Manager) se třemi okny](../../en/widgets/shots/window-manager-dialog.svg)

Plocha jej otevírá sama na příkaz `WindowManager` (Alt+0, Win+0) a zvolené okno přenese dopředu, takže aplikace
obvykle nepotřebuje nic víc než klávesu.

## Ve značkování

Dokument z něj odvozuje, aby změnil, co říká, nebo kterou stránku nápovědy žádá jeho tlačítko Help; v ručně psané
polovině je seznam `windows` a tlačítka `pick`, `shut`, `abandon` a `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## V Pythonu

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

Spouštějte jej jako každé dialogové okno, z úlohy, kterou obsluha zahájí, nikdy na něj nečekejte uvnitř obsluhy:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Vlastnosti

| Jméno | Co to je |
|---|---|
| `desktop` | Plocha, jejíž okna se vypisují; argument konstruktoru. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Znovu vypíše viditelná okna plochy, horní první. |
| `accept()` | Okno pod kurzorem: odpověď dialogového okna. |
| `close_selected()` | Zavře okno pod kurzorem, a pokud musí, nejdřív se zeptá. |

Je to [Dialog](dialog.md) o rozměrech 70 na 14, všechny obdélníky jsou z originálu. Close je zašedlé, dokud okno pod
kurzorem není `closable`, a dialogové okno se zavře, když se zavře poslední okno.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Enter, Alt+K | Odpoví oknem pod kurzorem |
| Alt+L | Zavře toto okno |
| 1 .. 9 | Odpoví oknem s tímto číslem |
| Esc | Zrušit |
| Alt+H | Nápověda: příkaz `Help` aplikace |

## Viz také

- [`WindowManagerDialog` v referenční příručce knihovny](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Okna a nabídky](../10-windows-and-menus.md)
