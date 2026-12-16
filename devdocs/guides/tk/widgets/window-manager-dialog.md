<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Penjire > Sanaw* (Alt+0): DOS Navigator-yň *Penjireler dolandyryjysy*. Ol [Desktop](desktop.md)-yň penjirelerini,
iň üstündäkisi birinji, [WindowList](window-list.md)-de sanawlaýar; OK kursoryň astyndaky penjire bilen jogap berýär,
*Ýapmak* şol penjiräni ýapýar we penjire galýança açyk galýar.

![Üç penjiräni sanawlaýan Windows Manager](../../en/widgets/shots/window-manager-dialog.svg)

`WindowManager` buýrugy üçin (Alt+0, Win+0) iş stoly ony özi açýar we saýlanan penjiräni öňe çykarýar, şonuň üçin
programma köplenç düwmeden başga hiç zat talap etmeýär.

## Belgilemede

Resminama onuň aýdýan zadyny ýa-da *Kömek* düwmesiniň haýsy kömek sahypasyny soraýandygyny üýtgetmek üçin ondan
önýär; el bilen ýazylan ýarymda sanaw `windows`, düwmeler bolsa `pick`, `shut`, `abandon` we `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python-da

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

Ony islendik dialog penjiresi ýaly, işleýjiniň içinde garaşman, işleýjiniň başladýan ýumşundan (task) işlediň:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Häsiýetler

| At | Näme |
|---|---|
| `desktop` | Penjireleri sanawlanýan iş stoly; konstruktoryň argumenti. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Iş stolunyň görünýän penjirelerini, iň üstündäkisi birinji, täzeden sanawlamak. |
| `accept()` | Kursoryň astyndaky penjire: dialog penjiresiniň jogaby. |
| `close_selected()` | Kursoryň astyndaky penjiräni ýapmak, gerek bolsa ilki soramak. |

Ol 70-e 14 [Dialog](dialog.md), her gönüburçlugy asyl nusgadaky ýaly. Kursoryň astyndaky penjire `closable` däl wagty
*Ýapmak* çal bolýar we soňky penjire ýapylanda dialog penjiresi hem ýapylýar.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Enter, Alt+K | Kursoryň astyndaky penjire bilen jogap bermek |
| Alt+L | Şol penjiräni ýapmak |
| 1 .. 9 | Şol belgili penjire bilen jogap bermek |
| Esc | Bes etmek |
| Alt+H | Kömek: programmanyň `Help` buýrugy |

## Şeýle hem serediň

- [`WindowManagerDialog` kitaphana salgylanmasynda](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Penjireler we menýular](../10-windows-and-menus.md)
