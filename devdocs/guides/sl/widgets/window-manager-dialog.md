<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Okno > Seznam* (Alt+0): *Upravitelj oken* iz DOS Navigatorja. Navede okna namizja [Desktop](desktop.md), zgornje
najprej, v gradniku [WindowList](window-list.md); OK odgovori z oknom pod kazalcem, *Zapri* zapre to okno in pogovorno
okno ostane odprto, dokler še kakšno ostaja.

![Upravitelj oken s seznamom treh oken](../../en/widgets/shots/window-manager-dialog.svg)

Namizje ga samo odpre za ukaz `WindowManager` (Alt+0, Win+0) in izbrano okno premakne v ospredje, zato aplikacija
navadno ne potrebuje nič več kot tipko.

## V oznakah

Dokument izpelje iz njega, da spremeni, kaj piše, ali katero stran pomoči zahteva njegov gumb Pomoč; v ročno napisani
polovici je seznam `windows`, gumbi pa `pick`, `shut`, `abandon` in `helper`:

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

Zaženite ga kot vsako pogovorno okno, iz opravila, ki ga zažene obravnavalnik, nikoli ga ne čakajte (await) znotraj
obravnavalnika:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Lastnosti

| Ime | Kaj je |
|---|---|
| `desktop` | Namizje, katerega okna so navedena; argument konstruktorja. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Znova navede vidna okna namizja, zgornje najprej. |
| `accept()` | Okno pod kazalcem: odgovor pogovornega okna. |
| `close_selected()` | Zapre okno pod kazalcem, prej vpraša, če je treba. |

Je [Dialog](dialog.md) velikosti 70 krat 14, vsak pravokotnik tak kot v izvirniku. *Zapri* je siv, dokler okno pod
kazalcem ni `closable`, pogovorno okno pa se zapre, ko se zapre zadnje okno.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Enter, Alt+K | Odgovori z oknom pod kazalcem |
| Alt+L | Zapre to okno |
| 1 .. 9 | Odgovori z oknom s to številko |
| Esc | Prekliče |
| Alt+H | Pomoč: ukaz `Help` aplikacije |

## Glejte tudi

- [`WindowManagerDialog` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Okna in meniji](../10-windows-and-menus.md)
