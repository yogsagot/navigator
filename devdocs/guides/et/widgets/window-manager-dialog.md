<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Aken > Loend* (Alt+0): DOS Navigatori *Aknahaldur*. See loetleb [Desktop](desktop.md)'i aknad, pealmise esimesena,
[WindowList](window-list.md)'is; OK vastab kursori all oleva aknaga, *Sulge* sulgeb selle akna ja jääb avatuks, kuni
aknaid veel on.

![Aknahaldur, mis loetleb kolme akent](../../en/widgets/shots/window-manager-dialog.svg)

Töölaud avab selle ise käsu `WindowManager` peale (Alt+0, Win+0) ja toob valitud akna ette, nii et rakendus vajab
tavaliselt ainult klahvi.

## Märgistuses

Dokument tuletatakse sellest, et muuta, mida see ütleb või millist abilehte selle nupp *Abi* küsib; käsitsi
kirjutatud pooles on loend `windows` ning nupud `pick`, `shut`, `abandon` ja `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Pythonis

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

Käivitage see nagu iga dialoogiaken, ülesandest, mille käsitleja käivitab, mitte kunagi käsitleja sees oodatuna:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Omadused

| Nimi | Mis see on |
|---|---|
| `desktop` | Töölaud, mille aknad loetletakse; konstruktori argument. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Loetleb töölaua nähtavad aknad uuesti, pealmise esimesena. |
| `accept()` | Kursori all olev aken: dialoogi vastus. |
| `close_selected()` | Sulgeb kursori all oleva akna, küsides enne, kui see peab. |

See on 70 korda 14 [Dialog](dialog.md), iga ristkülik nagu originaalis. *Sulge* on hall, kui kursori all olev aken
pole `closable`, ja dialoog sulgub, kui sulgub viimane aken.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Enter, Alt+K | Vastab kursori all oleva aknaga |
| Alt+L | Sulgeb selle akna |
| 1 .. 9 | Vastab selle numbriga aknaga |
| Esc | Loobub |
| Alt+H | Abi: rakenduse käsk `Help` |

## Vaata ka

- [`WindowManagerDialog` teegi teatmikus](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Aknad ja menüüd](../10-windows-and-menus.md)
