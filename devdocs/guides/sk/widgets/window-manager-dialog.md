<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Okno > Zoznam* (Alt+0): *Správca okien* z DOS Navigatora. Vypisuje okná pracovnej plochy ([Desktop](desktop.md)),
horné prvé, v [WindowList](window-list.md); OK odpovie oknom pod kurzorom, Zavrieť zavrie toto okno a dialógové
okno zostane otvorené, kým nejaké okná zostávajú.

![Dialógové okno Windows Manager so zoznamom troch okien](../../en/widgets/shots/window-manager-dialog.svg)

Pracovná plocha ho otvára sama pre príkaz `WindowManager` (Alt+0, Win+0) a vybrané okno presunie dopredu, takže
aplikácia zvyčajne nepotrebuje nič viac než kláves.

## V značkovaní

Dokument z neho odvodzuje, aby zmenil, čo hovorí, alebo o ktorú stránku pomocníka žiada jeho tlačidlo Pomoc; v ručne
písanej polovici je zoznam `windows` a tlačidlá `pick`, `shut`, `abandon` a `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## V Pythone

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

Spustite ho ako každé dialógové okno, z úlohy, ktorú obsluha spustí, nikdy naň nečakajte vo vnútri obsluhy:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Vlastnosti

| Názov | Čo to je |
|---|---|
| `desktop` | Pracovná plocha, ktorej okná sa vypisujú; argument konštruktora. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Znova vypíše viditeľné okná pracovnej plochy, horné prvé. |
| `accept()` | Okno pod kurzorom: odpoveď dialógového okna. |
| `close_selected()` | Zavrie okno pod kurzorom, ak treba, najprv sa opýta. |

Je to [Dialog](dialog.md) s rozmermi 70 na 14, každý obdĺžnik ako v origináli. Zavrieť je zošedené, kým okno pod
kurzorom nie je `closable`, a dialógové okno sa zavrie, keď sa zavrie posledné okno.

## Klávesy

| Kláves | Čo robí |
|---|---|
| Enter, Alt+K | Odpovie oknom pod kurzorom |
| Alt+L | Zavrie toto okno |
| 1 .. 9 | Odpovie oknom s týmto číslom |
| Esc | Zrušiť |
| Alt+H | Pomoc: príkaz `Help` aplikácie |

## Pozri tiež

- [`WindowManagerDialog` v referenčnej príručke knižnice](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Okná a ponuky](../10-windows-and-menus.md)
