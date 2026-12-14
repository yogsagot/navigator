<!-- source: 1c0cf3dcafd1 -->
# Desktop

Stratul pe care trăiesc ferestrele: `TDeskTop` din Turbo Vision, fără fundalul lui. Păstrează ordinea ferestrelor (cea
de deasupra are tastatura), le numerotează de la 1 la 9 și execută comenzile ferestrelor: mărire, următoarea,
închidere, mozaic, cascadă, lista. Un desktop nu desenează nimic el însuși, așa că între ferestre se vede ce se află în
spatele lui; aici, modelul de desktop al DOS Navigator.

![Două ferestre suprapuse pe un desktop, a doua deasupra și activă](../../en/widgets/shots/desktop.svg)

## În marcaj

Ferestrele declarate drept copii ai unui desktop se află pe el de la început, numerotate în ordine; ultima este
deasupra. Dreptunghiurile lor sunt stare pe care o schimbă utilizatorul, așa că primesc valori cu `=` și nu se leagă
niciodată.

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

Așezați desktopul acolo unde pot sta ferestrele, de obicei umplând banda dintre o bară de meniu și o bară de taste;
dimensiunea lui este legată de cel care îl așază, iar fiecare fereastră este readusă pe el când acesta se micșorează.

## În Python

`open()` adaugă o fereastră deasupra, o numerotează și îi dă tastatura:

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

Apoi, cu aplicația pornită:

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

## Proprietăți și metode

| Nume | Ce este |
|---|---|
| `active_window` | Fereastra de deasupra, care are tastatura; `None` pe un desktop gol. Reactivă. |
| `open_windows` | Ferestrele în ordinea în care au venit, un tuplu înlocuit când una se deschide sau se închide. Reactivă: legați-vă de ea pentru a le lista. |
| `open(window)` | Pune o fereastră deasupra, o numerotează și îi dă tastatura. |
| `activate(window)` | Ridică o fereastră și îi redă controlul care a avut ultimul tastatura ei. |
| `close_window(window)` | Scoate o fereastră; următoarea este activată, iar numerele se strâng. |
| `windows()` | Ferestrele, de jos în sus. |
| `window_numbered(n)` | Fereastra cu numărul *n*, dacă există. |
| `next_window()`, `previous_window()` | Activează fereastra următoare sau precedentă. |
| `tile()`, `cascade()`, `close_all()` | *Fereastră > Mozaic*, *Cascadă* și *Închide tot* din DOS Navigator. |

## Evenimente și taste

| Eveniment | Când |
|---|---|
| `OpenedEvent` | O fereastră a fost deschisă în timp ce aplicația rulează. |
| `EmptiedEvent` | Ultima fereastră a fost închisă. |

| Tastă | Ce face |
|---|---|
| Ctrl+F5 | Redimensionează sau mută fereastra activă |
| Alt+Z | Mărește fereastra activă |
| F9, Shift+F9 | Fereastra următoare sau precedentă |
| Ctrl+F4 | Închide fereastra activă |
| Alt+0, Win+0 | Lista ferestrelor |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Fereastra cu acel număr |

Tastele ajung la desktop după copiii ferestrei active, astfel că o fereastră poate lua una pentru sine.

## Vedeți și

- [`Desktop` în referința bibliotecii](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Ferestre și meniuri](../10-windows-and-menus.md)
