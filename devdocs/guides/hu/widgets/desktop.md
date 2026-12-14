<!-- source: 1c0cf3dcafd1 -->
# Desktop

A réteg, amelyen az ablakok élnek: a Turbo Vision `TDeskTop` osztálya, a háttere nélkül. Nyilvántartja az ablakok
sorrendjét (a legfelső kapja a billentyűzetet), 1-től 9-ig megszámozza őket, és végrehajtja az ablakparancsokat:
nagyítás, következő, bezárás, mozaik, lépcsőzetes elrendezés, a lista. Az asztal maga semmit sem rajzol, így az
ablakok között az látszik, ami mögötte van; itt ez a DOS Navigator asztalmintája.

![Két egymást átfedő ablak egy asztalon, a második felül van és aktív](../../en/widgets/shots/desktop.svg)

## A jelölőnyelvben

Az asztal gyermekeiként deklarált ablakok kezdettől rajta vannak, sorrendben megszámozva; az utolsó van felül. A
téglalapjuk olyan állapot, amelyet a felhasználó megváltoztat, ezért `=` jellel adják meg őket, soha nem kötéssel.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Az asztalt oda helyezze, ahová az ablakok kerülhetnek, általában a menüsor és a billentyűsor közötti sávot kitöltve;
a méretét az köti, aki elhelyezi, és ha összezsugorodik, minden ablakot visszahúz magára.

## Pythonban

Az `open()` felülre tesz egy ablakot, megszámozza, és neki adja a billentyűzetet:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Ezután, futó alkalmazás mellett:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Tulajdonságok és metódusok

| Név | Mi ez |
|---|---|
| `active_window` | A legfelső ablak, amelyé a billentyűzet; üres asztalon `None`. Reaktív. |
| `open_windows` | Az ablakok érkezési sorrendben, egy tuple, amelyet lecserél, amikor egy ablak megnyílik vagy bezárul. Reaktív: kösse hozzá, ha listázni akarja őket. |
| `open(window)` | Egy ablakot felülre tesz, megszámozza és neki adja a billentyűzetet. |
| `activate(window)` | Felemel egy ablakot, és visszaadja neki azt a vezérlőelemet, amelyé utoljára a billentyűzet volt. |
| `close_window(window)` | Levesz egy ablakot; a következő lesz aktív, és a számok összezáródnak. |
| `windows()` | Az ablakok alulról felfelé. |
| `window_numbered(n)` | Az *n* számú ablak, ha van ilyen. |
| `next_window()`, `previous_window()` | A következő vagy az előző ablak aktiválása. |
| `tile()`, `cascade()`, `close_all()` | A DOS Navigator *Ablak > Mozaik*, *Lépcsőzetes* és *Mind bezárása* parancsa. |

## Események és billentyűk

| Esemény | Mikor |
|---|---|
| `OpenedEvent` | Egy ablak megnyílt, miközben az alkalmazás fut. |
| `EmptiedEvent` | Az utolsó ablak bezárult. |

| Billentyű | Mit csinál |
|---|---|
| Ctrl+F5 | Az aktív ablak méretezése vagy mozgatása |
| Alt+Z | Az aktív ablak nagyítása |
| F9, Shift+F9 | A következő vagy az előző ablak |
| Ctrl+F4 | Az aktív ablak bezárása |
| Alt+0, Win+0 | Az ablakok listája |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Az adott számú ablak |

A billentyűk az aktív ablak saját gyermekei után jutnak el az asztalhoz, így egy ablak egy billentyűt magának is
megtarthat.

## Lásd még

- [`Desktop` a könyvtári referenciában](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Ablakok és menük](../10-windows-and-menus.md)
