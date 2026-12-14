<!-- source: 7ab097e11283 -->
# Window

Keretes ablak egy [Desktop](desktop.md)-on, amelyet a felhasználó húzhat, átméretezhet, nagyíthat és bezárhat: a
Turbo Vision `TWindow`-ja. Az ablakok átfedik egymást; a legfelső az aktív, és nála van a billentyűzet.

![Egy „Bookmarks” című ablak egy listával](../../en/widgets/shots/window.svg)

## A jelölőnyelvben

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

A téglalap állapot: a húzás, az átméretezés és a nagyítás értéket ad az `x`-nek, `y`-nak, `width`-nek és
`height`-nak, ezért kezdőértéket `=`-vel adjon nekik, soha ne kötéssel.

## Pythonban

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Egy ablak úgy jelenik meg, hogy megnyitják egy asztalon, amely megszámozza, legfelülre teszi és neki adja a
billentyűzetet:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `title` | `""` | A felső szélen középen jelenik meg. |
| `number` | `0` | A helye a Win+1 .. Win+9 között és az ablaksávon; az asztal adja. |
| `closable` | `True` | Kirajzolódik-e a `[■]` ikon, és bezárja-e az ablakot. |
| `zoomable` | `True` | Kirajzolódik-e a `[↑]` ikon, és nagyít-e a címre való dupla kattintás. |
| `resizable` | `True` | A jobb alsó sarok fogantyú-e. |
| `tileable` | `True` | Elrendezi-e az *Ablak > Mozaik* és a *Lépcsőzetes*. |
| `min_width`, `min_height` | `16`, `6` | A legkisebb méret, amekkorára az átméretezés teheti. |
| `zoomed` | `False` | Kitölti-e az egész asztalt; a `toggle_zoom()` váltja, soha nem kötött. |
| `first_focus` | `None` | A vezérlőelem, amelyre a billentyűzet kerül, valahányszor aktívvá válik. |
| `local_menu` | `None` | A menü, amelyet egy jobb kattintás vagy a Shift+F10 nyit meg fölötte; lásd [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Amit az F1 mutat, amíg aktív. |

Az az ablak, amelynek van mit elveszítenie, `True`-t ad vissza a `must_ask()`-ből, és az `ask_to_close()`-ban kérdez;
a bezáró ikon, a Ctrl+F4, a *Mind bezárása* és a kilépés ezeken megy át.

## Billentyűk

Az asztal billentyűi az aktív ablakra hatnak:

| Billentyű | Mit csinál |
|---|---|
| Ctrl+F5 | Méretezés és mozgatás: a nyilak mozgatnak, a Shift+nyilak méreteznek, az Enter megtartja, az Esc visszavonja |
| Alt+Z | Nagyítás, vagy vissza |
| F9, Shift+F9 | A következő vagy az előző ablak |
| Ctrl+F4 | Bezárás |
| Alt+0 | Az ablaklista ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Az adott számú ablak |

A címen húzva mozgatja, a fogantyún húzva átméretezi, a `[■]`-re kattintva bezárja.

## Lásd még

- [`Window` a könyvtári referenciában](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Ablakok és menük](../10-windows-and-menus.md)
