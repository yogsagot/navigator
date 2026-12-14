<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Ablak > Lista* (Alt+0): a DOS Navigator *Ablakkezelő* párbeszédablaka. Egy [Desktop](desktop.md) ablakait
listázza, a legfelsővel kezdve, egy [WindowList](window-list.md)-ben; az OK a kurzor alatti ablakkal válaszol, a
Bezárás bezárja azt az ablakot, és nyitva marad, amíg marad még ablak.

![Az Ablakkezelő három ablakot listáz](../../en/widgets/shots/window-manager-dialog.svg)

Az asztal maga nyitja meg a `WindowManager` parancsra (Alt+0, Win+0), és előrehozza a választott ablakot, így egy
alkalmazásnak általában a billentyűn kívül semmi másra nincs szüksége.

## A jelölőnyelvben

Egy dokumentum azért származtat belőle, hogy megváltoztassa, mit ír ki, vagy melyik súgóoldalt kéri a Súgó gombja;
a kézzel írt félben a lista a `windows`, a gombok pedig a `pick`, `shut`, `abandon` és `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Pythonban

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

Futtassa úgy, mint bármely párbeszédablakot, egy olyan feladatból, amelyet a kezelő indít el, sosem a kezelőn belül
bevárva:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Tulajdonságok

| Név | Mi ez |
|---|---|
| `desktop` | Az asztal, amelynek ablakai listázva vannak; a konstruktor argumentuma. |
| `windows` | A [WindowList](window-list.md). |
| `refresh()` | Újra listázza az asztal látható ablakait, a legfelsővel kezdve. |
| `accept()` | A kurzor alatti ablak: a párbeszédablak válasza. |
| `close_selected()` | Bezárja a kurzor alatti ablakot, ha kell, előbb rákérdezve. |

Egy 70×14-es [Dialog](dialog.md), minden téglalapja az eredetié. A Bezárás szürke, amíg a kurzor alatti ablak nem
`closable`, és a párbeszédablak bezárul, amikor az utolsó ablak is.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Enter, Alt+K | Válasz a kurzor alatti ablakkal |
| Alt+L | Bezárja azt az ablakot |
| 1 .. 9 | Válasz az adott számú ablakkal |
| Esc | Mégse |
| Alt+H | Súgó: az alkalmazás `Help` parancsa |

## Lásd még

- [`WindowManagerDialog` a könyvtári referenciában](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Ablakok és menük](../10-windows-and-menus.md)
