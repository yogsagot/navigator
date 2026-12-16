<!-- source: 52603f794f43 -->
# WindowManagerDialog

Gluggi > Listi (Alt+0): *Gluggastjóri* DOS Navigator. Hann sýnir glugga [Desktop](desktop.md), efsta fyrst, í
[WindowList](window-list.md); *Í lagi* svarar með glugganum undir bendlinum, *Loka* lokar þeim glugga og helst uppi meðan
einhverjir eru eftir.

![Gluggastjórinn sýnir þrjá glugga](../../en/widgets/shots/window-manager-dialog.svg)

Skjáborðið opnar hann sjálft fyrir skipunina `WindowManager` (Alt+0, Win+0) og færir valda gluggann fram, svo forrit
þarf yfirleitt ekkert meira en lykilinn.

## Í ívafi

Skjal leiðir af honum til að breyta því sem hann segir eða hvaða hjálparsíðu hnappurinn *Hjálp* biður um; í handskrifaða
helmingnum er listinn `windows` og hnapparnir `pick`, `shut`, `abandon` og `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Í Python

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

Keyrðu hann eins og hvern annan svarglugga, úr verki sem meðhöndlarinn ræsir, aldrei með bið inni í meðhöndlaranum:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Eiginleikar

| Nafn | Hvað það er |
|---|---|
| `desktop` | Skjáborðið sem gluggarnir eru sýndir af; viðfang smiðsins. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Sýnir sýnilega glugga skjáborðsins aftur, efsta fyrst. |
| `accept()` | Glugginn undir bendlinum: svar svargluggans. |
| `close_selected()` | Lokar glugganum undir bendlinum, og spyr fyrst ef hann verður. |

Hann er [Dialog](dialog.md) af stærðinni 70 sinnum 14, hver ferhyrningur eins og í upprunalegu útgáfunni. *Loka* er
gráað meðan glugginn undir bendlinum er ekki `closable`, og svarglugginn lokast þegar síðasti glugginn gerir það.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Enter, Alt+K | Svarar með glugganum undir bendlinum |
| Alt+L | Lokar þeim glugga |
| 1 .. 9 | Svarar með glugganum með því númeri |
| Esc | Hættir við |
| Alt+H | Hjálp: skipunin `Help` forritsins |

## Sjá einnig

- [`WindowManagerDialog` í uppflettiriti forritasafns](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Gluggar og valmyndir](../10-windows-and-menus.md)
