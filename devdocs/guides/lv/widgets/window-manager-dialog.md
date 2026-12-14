<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Logs > Saraksts* (Alt+0): DOS Navigator *Logu pārvaldnieks*. Tas parāda [Desktop](desktop.md) logus, augšējo
pirmo, sarakstā [WindowList](window-list.md); OK atbild ar logu zem kursora, Aizvērt aizver šo logu un paliek atvērts,
kamēr vēl kāds logs ir palicis.

![Logu pārvaldnieks, kas parāda trīs logus](../../en/widgets/shots/window-manager-dialog.svg)

Darbvirsma to atver pati komandai `WindowManager` (Alt+0, Win+0) un izvēlēto logu izceļ priekšplānā, tāpēc lietotnei
parasti nekas vairāk par taustiņu nav vajadzīgs.

## Iezīmēšanā

Dokuments atvasina no tā, lai mainītu, ko tas saka, vai kuru palīdzības lapu prasa tā poga Palīdzība; ar roku
rakstītajā pusē saraksts ir `windows` un pogas `pick`, `shut`, `abandon` un `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python kodā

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

Palaidiet to kā jebkuru dialogu, no uzdevuma, ko sāk apstrādātājs, nekad negaidot to apstrādātājā:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Īpašības

| Nosaukums | Kas tas ir |
|---|---|
| `desktop` | Darbvirsma, kuras logi tiek parādīti; konstruktora arguments. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Vēlreiz parāda darbvirsmas redzamos logus, augšējo pirmo. |
| `accept()` | Logs zem kursora: dialoga atbilde. |
| `close_selected()` | Aizver logu zem kursora, vispirms pajautājot, ja tam tā jādara. |

Tas ir 70 reiz 14 liels [Dialog](dialog.md), katrs taisnstūris kā oriģinālā. Aizvērt ir pelēka, kamēr logs zem
kursora nav `closable`, un dialogs aizveras, kad aizveras pēdējais logs.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Enter, Alt+K | Atbild ar logu zem kursora |
| Alt+L | Aizver šo logu |
| 1 .. 9 | Atbild ar logu ar šo numuru |
| Esc | Atceļ |
| Alt+H | Palīdzība: lietotnes komanda `Help` |

## Skatīt arī

- [`WindowManagerDialog` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Logi un izvēlnes](../10-windows-and-menus.md)
