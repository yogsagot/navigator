<!-- source: 7ab097e11283 -->
# Window

Logs ar rāmi uz [Desktop](desktop.md), ko lietotājs var vilkt, mainīt tā izmēru, palielināt un aizvērt: Turbo Vision
`TWindow`. Logi pārklājas; augšējais ir aktīvs, un tam ir tastatūra.

![Logs ar virsrakstu „Bookmarks”, kurā ir saraksts](../../en/widgets/shots/window.svg)

## Iezīmēšanā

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

Taisnstūris ir stāvoklis: vilkšana, izmēra maiņa un palielināšana piešķir `x`, `y`, `width` un `height`, tāpēc dodiet
tiem sākuma vērtības ar `=`, nekad ne piesaisti.

## Python kodā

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

Logu parāda, atverot to uz darbvirsmas, kas to numurē, novieto augšā un dod tam tastatūru:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `title` | `""` | Rādīts centrēts uz augšējās malas. |
| `number` | `0` | Tā vieta Win+1 .. Win+9 un logu joslā; to piešķir darbvirsma. |
| `closable` | `True` | Vai tiek zīmēta ikona `[■]` un vai tā logu aizver. |
| `zoomable` | `True` | Vai tiek zīmēta ikona `[↑]` un vai dubultklikšķis uz virsraksta to palielina. |
| `resizable` | `True` | Vai apakšējais labais stūris ir tvēriens. |
| `tileable` | `True` | Vai *Logs > Izklāt* un *Kaskāde* to sakārto. |
| `min_width`, `min_height` | `16`, `6` | Mazākais izmērs, līdz kuram to drīkst samazināt. |
| `zoomed` | `False` | Aizpilda visu darbvirsmu; pārslēdz ar `toggle_zoom()`, nekad nepiesaista. |
| `first_focus` | `None` | Vadīkla, uz kuru pāriet tastatūra ikreiz, kad logs kļūst aktīvs. |
| `local_menu` | `None` | Izvēlne, ko virs tā atver labais klikšķis vai Shift+F10; skatiet [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Ko rāda F1, kamēr logs ir aktīvs. |

Logs, kam ir ko zaudēt, no `must_ask()` atgriež `True` un jautā metodē `ask_to_close()`; caur tām iet aizvēršanas
ikona, Ctrl+F4, *Aizvērt visus* un iziešana.

## Taustiņi

Darbvirsmas taustiņi darbojas ar aktīvo logu:

| Taustiņš | Ko tas dara |
|---|---|
| Ctrl+F5 | Izmērs un pārvietošana: bultiņas pārvieto, Shift+bultiņas maina izmēru, Enter patur, Esc atceļ |
| Alt+Z | Palielina vai atgriež iepriekšējo izmēru |
| F9, Shift+F9 | Nākamais vai iepriekšējais logs |
| Ctrl+F4 | Aizver |
| Alt+0 | Logu saraksts ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Logs ar šo numuru |

Vilkšana aiz virsraksta to pārvieto, vilkšana aiz tvēriena maina tā izmēru, klikšķis uz `[■]` to aizver.

## Skatīt arī

- [`Window` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Logi un izvēlnes](../10-windows-and-menus.md)
