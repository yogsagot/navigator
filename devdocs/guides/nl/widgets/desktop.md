<!-- source: 1c0cf3dcafd1 -->
# Desktop

De laag waarop vensters leven: `TDeskTop` van Turbo Vision, zonder zijn achtergrond. Hij houdt de volgorde van de vensters bij (het bovenste heeft het toetsenbord), nummert ze van 1 tot 9 en voert de vensteropdrachten uit: zoomen, volgende, sluiten, naast elkaar zetten, trapsgewijs schikken, de lijst. Een bureaublad tekent zelf niets, zodat wat erachter ligt tussen de vensters door zichtbaar is; hier is dat het bureaubladpatroon van DOS Navigator.

![Twee overlappende vensters op een bureaublad, het tweede bovenop en actief](../../en/widgets/shots/desktop.svg)

## In opmaak

Vensters die als kinderen van een bureaublad worden gedeclareerd staan er vanaf het begin op, op volgorde genummerd; het laatste ligt bovenop. Hun rechthoeken zijn toestand die de gebruiker verandert, dus ze worden met `=` gegeven, nooit gebonden.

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

Plaats het bureaublad waar de vensters mogen komen, meestal als vulling van de strook tussen een menubalk en een toetsenbalk; zijn grootte wordt gebonden door wie hem plaatst, en elk venster wordt er weer op teruggetrokken wanneer hij krimpt.

## In Python

`open()` voegt bovenop een venster toe, nummert het en geeft het het toetsenbord:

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

Daarna, terwijl de applicatie draait:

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

## Eigenschappen en methoden

| Naam | Wat het is |
|---|---|
| `active_window` | Het bovenste venster, dat het toetsenbord heeft; `None` op een leeg bureaublad. Reactief. |
| `open_windows` | De vensters in de volgorde waarin ze kwamen, een tuple die wordt vervangen wanneer er een opent of sluit. Reactief: bind eraan om ze op te sommen. |
| `open(window)` | Zet een venster bovenop, nummert het en geeft het het toetsenbord. |
| `activate(window)` | Brengt een venster naar voren en geeft het het besturingselement terug dat het laatst zijn toetsenbord had. |
| `close_window(window)` | Haalt een venster weg; het volgende wordt geactiveerd en de nummers sluiten aan. |
| `windows()` | De vensters, van onder naar boven. |
| `window_numbered(n)` | Het venster met nummer *n*, als dat er is. |
| `next_window()`, `previous_window()` | Activeert het volgende of vorige venster. |
| `tile()`, `cascade()`, `close_all()` | *Venster > Naast elkaar*, *Trapsgewijs* en *Alles sluiten* van DOS Navigator. |

## Events en toetsen

| Event | Wanneer |
|---|---|
| `OpenedEvent` | Er is een venster geopend terwijl de applicatie draait. |
| `EmptiedEvent` | Het laatste venster is gesloten. |

| Toets | Wat het doet |
|---|---|
| Ctrl+F5 | Wijzigt de grootte of positie van het actieve venster |
| Alt+Z | Zoomt het actieve venster |
| F9, Shift+F9 | Het volgende of vorige venster |
| Ctrl+F4 | Sluit het actieve venster |
| Alt+0, Win+0 | De lijst van vensters |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Het venster met dat nummer |

De toetsen bereiken het bureaublad na de eigen kinderen van het actieve venster, zodat een venster er een voor zichzelf kan nemen.

## Zie ook

- [`Desktop` in de bibliotheekreferentie](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Vensters en menu's](../10-windows-and-menus.md)
