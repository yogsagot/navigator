<!-- source: 7ab097e11283 -->
# Window

Uokviren prozor na [Desktop](desktop.md) koji korisnik može vući, mijenjati mu veličinu, uvećati i zatvoriti: Turbo
Visionov `TWindow`. Prozori se preklapaju; gornji je aktivan i ima tipkovnicu.

![Prozor naslovljen „Bookmarks“ koji sadrži popis](../../en/widgets/shots/window.svg)

## U označavanju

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

Pravokutnik je stanje: povlačenje, promjena veličine i uvećanje dodjeljuju `x`, `y`, `width` i `height`, pa im
dajte početne vrijednosti sa `=`, nikad vezanjem.

## U Pythonu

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

Prozor se prikazuje otvaranjem na radnoj površini, koja ga numerira, stavlja na vrh i daje mu tipkovnicu:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `title` | `""` | Prikazuje se centrirano na gornjem rubu. |
| `number` | `0` | Njegovo mjesto u Win+1 .. Win+9 i na traci prozora; dodjeljuje ga radna površina. |
| `closable` | `True` | Iscrtava li se ikona `[■]` i zatvara li ga. |
| `zoomable` | `True` | Iscrtava li se ikona `[↑]` i uvećava li dvoklik na naslov. |
| `resizable` | `True` | Je li donji desni kut hvatište za promjenu veličine. |
| `tileable` | `True` | Raspoređuju li ga *Prozor > Popločaj* i *Kaskadno*. |
| `min_width`, `min_height` | `16`, `6` | Najmanja veličina na koju ga promjena veličine smije svesti. |
| `zoomed` | `False` | Ispunjava li cijelu radnu površinu; mijenja ga `toggle_zoom()`, nikad se ne veže. |
| `first_focus` | `None` | Kontrola u koju tipkovnica ide kad god postane aktivan. |
| `local_menu` | `None` | Izbornik koji desni klik ili Shift+F10 otvara iznad njega; vidi [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Ono što F1 prikazuje dok je aktivan. |

Prozor koji ima nešto za izgubiti vraća `True` iz `must_ask()` i pita u `ask_to_close()`; kroz njih prolaze ikona za
zatvaranje, Ctrl+F4, *Zatvori sve* i izlaz.

## Tipke

Tipke radne površine djeluju na aktivni prozor:

| Tipka | Što radi |
|---|---|
| Ctrl+F5 | Veličina i pomicanje: strelice pomiču, Shift+strelice mijenjaju veličinu, Enter zadržava, Esc poništava |
| Alt+Z | Uvećava ili vraća veličinu |
| F9, Shift+F9 | Sljedeći ili prethodni prozor |
| Ctrl+F4 | Zatvara |
| Alt+0 | Popis prozora ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Prozor s tim brojem |

Povlačenje za naslov pomiče ga, povlačenje za hvatište mijenja mu veličinu, klik na `[■]` zatvara ga.

## Vidi također

- [`Window` u referentnom priručniku knjižnice](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Prozori i izbornici](../10-windows-and-menus.md)
