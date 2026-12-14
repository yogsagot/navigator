<!-- source: 1c0cf3dcafd1 -->
# Desktop

La capa on viuen les finestres: el `TDeskTop` de Turbo Vision, sense el fons. Manté l'ordre de les finestres (la de dalt
té el teclat), les numera de l'1 al 9 i executa les ordres de finestra: ampliar, següent, tancar, mosaic, cascada, la
llista. Un escriptori no pinta res per si mateix, de manera que el que hi ha al darrere es veu entre les finestres; aquí
és el patró d'escriptori de DOS Navigator.

![Dues finestres superposades en un escriptori, la segona a sobre i activa](../../en/widgets/shots/desktop.svg)

## En marcatge

Les finestres declarades com a fills d'un escriptori hi són des del principi, numerades en ordre; l'última queda a
sobre. Els seus rectangles són un estat que canvia l'usuari, de manera que es donen amb `=`, mai vinculats.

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

Col·loqueu l'escriptori allà on poden anar les finestres, normalment omplint la franja entre una barra de menús i una
barra de tecles; la seva mida la vincula qui el col·loca, i cada finestra hi torna a entrar quan s'encongeix.

## En Python

`open()` afegeix una finestra a sobre, la numera i li dona el teclat:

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

Després, amb l'aplicació en marxa:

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

## Propietats i mètodes

| Nom | Què és |
|---|---|
| `active_window` | La finestra de dalt, que té el teclat; `None` en un escriptori buit. Reactiva. |
| `open_windows` | Les finestres en l'ordre en què han arribat, una tupla que se substitueix quan se n'obre o se'n tanca una. Reactiva: vinculeu-vos-hi per llistar-les. |
| `open(window)` | Posa una finestra a sobre, la numera i li dona el teclat. |
| `activate(window)` | Aixeca una finestra i li torna el control que tenia el seu teclat per última vegada. |
| `close_window(window)` | Treu una finestra; s'activa la següent i els números es reajusten. |
| `windows()` | Les finestres, de baix a dalt. |
| `window_numbered(n)` | La finestra amb el número *n*, si n'hi ha. |
| `next_window()`, `previous_window()` | Activa la finestra següent o l'anterior. |
| `tile()`, `cascade()`, `close_all()` | *Finestra > Mosaic*, *Cascada* i *Tanca-ho tot* de DOS Navigator. |

## Esdeveniments i tecles

| Esdeveniment | Quan |
|---|---|
| `OpenedEvent` | S'ha obert una finestra mentre l'aplicació s'executa. |
| `EmptiedEvent` | S'ha tancat l'última finestra. |

| Tecla | Què fa |
|---|---|
| Ctrl+F5 | Canvia la mida de la finestra activa o la mou |
| Alt+Z | Amplia la finestra activa |
| F9, Shift+F9 | La finestra següent o l'anterior |
| Ctrl+F4 | Tanca la finestra activa |
| Alt+0, Win+0 | La llista de finestres |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | La finestra d'aquest número |

Les tecles arriben a l'escriptori després dels fills de la finestra activa, de manera que una finestra se'n pot quedar
alguna per a ella.

## Vegeu també

- [`Desktop` a la referència de la biblioteca](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Finestres i menús](../10-windows-and-menus.md)
