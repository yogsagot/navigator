<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Dritarja > Lista* (Alt+0): *Menaxheri i dritareve* i DOS Navigator. Liston dritaret e një [Desktop](desktop.md), nga
e sipërmja, në një [WindowList](window-list.md); OK përgjigjet me dritaren nën kursor, *Mbyll* e mbyll atë dritare dhe
mbetet e hapur sa kohë që ka të tjera.

![Menaxheri i dritareve që liston tri dritare](../../en/widgets/shots/window-manager-dialog.svg)

Desktopi e hap vetë për komandën `WindowManager` (Alt+0, Win+0) dhe sjell përpara dritaren e zgjedhur, prandaj një
aplikacioni zakonisht nuk i duhet asgjë më shumë se tasti.

## Në shënjim

Një dokument rrjedh prej tij për të ndryshuar atë që thotë ose cilën faqe ndihme kërkon butoni i tij *Ndihmë*; në
gjysmën e shkruar me dorë lista është `windows` dhe butonat `pick`, `shut`, `abandon` dhe `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Në Python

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

Ekzekutojeni si çdo kuti dialogu, nga një detyrë që e nis trajtuesi, kurrë duke e pritur (await) brenda trajtuesit:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Vetitë

| Emri | Çfarë është |
|---|---|
| `desktop` | Desktopi dritaret e të cilit listohen; argumenti i konstruktorit. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Liston përsëri dritaret e dukshme të desktopit, nga e sipërmja. |
| `accept()` | Dritarja nën kursor: përgjigjja e kutisë së dialogut. |
| `close_selected()` | Mbyll dritaren nën kursor, duke pyetur më parë nëse duhet. |

Është një [Dialog](dialog.md) 70 me 14, me çdo drejtkëndësh si në origjinal. *Mbyll* është gri sa kohë që dritarja nën
kursor nuk është `closable`, dhe kutia e dialogut mbyllet kur mbyllet dritarja e fundit.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Enter, Alt+K | Përgjigjet me dritaren nën kursor |
| Alt+L | Mbyll atë dritare |
| 1 .. 9 | Përgjigjet me dritaren me atë numër |
| Esc | Anulon |
| Alt+H | Ndihma: komanda `Help` e aplikacionit |

## Shihni edhe

- [`WindowManagerDialog` në referencën e bibliotekës](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Dritaret dhe menytë](../10-windows-and-menus.md)
