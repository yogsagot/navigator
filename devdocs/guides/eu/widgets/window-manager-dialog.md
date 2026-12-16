<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Leihoa > Zerrenda* (Alt+0): DOS Navigator-en *Leiho-kudeatzailea*. [Desktop](desktop.md) baten leihoak zerrendatzen
ditu, goikoa lehenik, [WindowList](window-list.md) batean; OK botoiak kurtsorearen azpiko leihoarekin erantzuten du,
Close botoiak leiho hori ixten du eta irekita geratzen da leihoren bat geratzen den bitartean.

![Leiho-kudeatzailea hiru leiho zerrendatzen](../../en/widgets/shots/window-manager-dialog.svg)

Mahaigainak berak irekitzen du `WindowManager` komandoarentzat (Alt+0, Win+0) eta aukeratutako leihoa aurrera
ekartzen du; beraz, aplikazio batek normalean ez du teklaz gain ezer behar.

## Markaketan

Dokumentu bat hartatik eratortzen da zer dioen aldatzeko edo bere Help botoiak zein laguntza-orri eskatzen duen
aldatzeko; eskuz idatzitako erdian zerrenda `windows` da eta botoiak `pick`, `shut`, `abandon` eta `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Pythonen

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

Exekutatu beste edozein elkarrizketa-koadro bezala, kudeatzaileak abiarazten duen ataza batetik, inoiz ez
kudeatzailearen barruan itxaronda (await):

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Propietateak

| Izena | Zer den |
|---|---|
| `desktop` | Leihoak zerrendatzen zaizkion mahaigaina; eraikitzailearen argumentua. |
| `windows` | [WindowList](window-list.md) zerrenda. |
| `refresh()` | Zerrendatu berriro mahaigaineko leiho ikusgaiak, goikoa lehenik. |
| `accept()` | Kurtsorearen azpiko leihoa: elkarrizketa-koadroaren erantzuna. |
| `close_selected()` | Itxi kurtsorearen azpiko leihoa, behar badu lehenik galdetuz. |

70 bider 14ko [Dialog](dialog.md) bat da, laukizuzen guztiak jatorrizkoarenak dituela. Close botoia grisez ageri da
kurtsorearen azpiko leihoa `closable` ez den bitartean, eta elkarrizketa-koadroa azken leihoa ixten denean ixten da.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Enter, Alt+K | Erantzun kurtsorearen azpiko leihoarekin |
| Alt+L | Itxi leiho hori |
| 1 .. 9 | Erantzun zenbaki hori duen leihoarekin |
| Esc | Utzi |
| Alt+H | Laguntza: aplikazioaren `Help` komandoa |

## Ikusi hauek ere

- [`WindowManagerDialog` liburutegiaren erreferentzian](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Leihoak eta menuak](../10-windows-and-menus.md)
