<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Prozor > Popis* (Alt+0): *Upravitelj prozora* DOS Navigatora. Prikazuje prozore radne površine [Desktop](desktop.md),
od gornjeg prema dolje, u popisu [WindowList](window-list.md); *OK* odgovara prozorom pod pokazivačem, *Zatvori*
zatvara taj prozor i ostaje otvoren dok god ih ima.

![Windows Manager s popisom triju prozora](../../en/widgets/shots/window-manager-dialog.svg)

Radna površina ga sama otvara za naredbu `WindowManager` (Alt+0, Win+0) i dovodi odabrani prozor naprijed, pa
aplikaciji obično ne treba ništa više od tipke.

## U označavanju

Dokument se izvodi iz njega da bi promijenio što prikazuje ili koju stranicu pomoći traži njegov gumb *Pomoć*; u ručno
pisanoj polovici popis je `windows`, a gumbi `pick`, `shut`, `abandon` i `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## U Pythonu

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

Pokrenite ga kao svaki dijaloški okvir, iz zadatka koji rukovatelj pokreće, nikad ga ne čekajući (await) unutar
rukovatelja:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Svojstva

| Naziv | Što je |
|---|---|
| `desktop` | Radna površina čiji se prozori prikazuju; argument konstruktora. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Ponovno prikazuje vidljive prozore radne površine, od gornjeg prema dolje. |
| `accept()` | Prozor pod pokazivačem: odgovor dijaloškog okvira. |
| `close_selected()` | Zatvara prozor pod pokazivačem, najprije pitajući ako mora. |

To je [Dialog](dialog.md) veličine 70 puta 14, sa svim pravokutnicima kao u izvorniku. *Zatvori* je zasivljen dok
prozor pod pokazivačem nije `closable`, a dijaloški okvir se zatvara kad se zatvori posljednji prozor.

## Tipke

| Tipka | Što radi |
|---|---|
| Enter, Alt+K | Odgovara prozorom pod pokazivačem |
| Alt+L | Zatvara taj prozor |
| 1 .. 9 | Odgovara prozorom s tim brojem |
| Esc | Odustaje |
| Alt+H | Pomoć: naredba `Help` aplikacije |

## Vidi također

- [`WindowManagerDialog` u referentnom priručniku knjižnice](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Prozori i izbornici](../10-windows-and-menus.md)
